"""The running program: HTTP interface and real renders."""
import http.client, json, pathlib, shutil, subprocess, sys, tempfile, threading, time, unittest
from tests.common import CODE, MODS, rally

FF, FP = shutil.which("ffmpeg"), shutil.which("ffprobe")


class Server(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.video = pathlib.Path(self.dir.name) / "game.mp4"
        self.video.write_bytes(bytes(range(256)) * 8)

    def run_server(self, mod):
        srv = mod.ThreadingHTTPServer(("127.0.0.1", 0), mod.Handler)
        srv.daemon_threads = True
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)
        mod.STATE.update(video=str(self.video), ffmpeg=None, job=None)
        return srv.server_address[1]

    def call(self, port, method, path, body=None, headers=None):
        c = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
        c.request(method, path, None if body is None else json.dumps(body), headers or {})
        r = c.getresponse()
        data = r.read()
        c.close()
        return r, data

    def test_api(self):
        for lang, mod in MODS.items():
            with self.subTest(lang=lang):
                port = self.run_server(mod)
                r, page = self.call(port, "GET", "/")
                self.assertEqual(r.status, 200)
                self.assertIn(mod.VERSION.encode(), page)
                self.assertNotIn(b"__VERSION__", page)

                r, d = self.call(port, "POST", "/fold", dict(doc=dict(events=rally("AAB"))))
                d = json.loads(d)
                self.assertEqual((d["cur"]["a"], d["cur"]["b"], d["ok"]), (2, 1, True))

                r, d = self.call(port, "GET", "/state")
                self.assertEqual(json.loads(d)["defaultName"], "game.cut.mp4")

                _, d = self.call(port, "POST", "/out-name", dict(name="game"))
                self.assertFalse(json.loads(d)["ok"])            # would overwrite the source
                _, d = self.call(port, "POST", "/out-name", dict(name="final"))
                self.assertTrue(json.loads(d)["ok"])

                r, _ = self.call(port, "POST", "/render", dict(doc={}))
                self.assertEqual(r.status, 400)                  # no ffmpeg
                r, _ = self.call(port, "GET", "/nope")
                self.assertEqual(r.status, 404)

    def test_other_websites_are_refused(self):
        port = self.run_server(MODS["zh"])
        r, _ = self.call(port, "POST", "/fold", {}, {"Origin": "https://evil.example"})
        self.assertEqual(r.status, 403)
        r, _ = self.call(port, "POST", "/fold", {}, {"Origin": f"http://127.0.0.1:{port}"})
        self.assertEqual(r.status, 200)

    def test_video_ranges(self):
        port = self.run_server(MODS["zh"])
        raw = self.video.read_bytes()
        for rng, want in (("bytes=0-9", raw[:10]), ("bytes=2000-", raw[2000:]), ("bytes=-5", raw[-5:])):
            r, d = self.call(port, "GET", "/video", headers={"Range": rng})
            self.assertEqual((r.status, d), (206, want), rng)
        r, _ = self.call(port, "GET", "/video", headers={"Range": "bytes=99999-"})
        self.assertEqual(r.status, 416)


@unittest.skipUnless(FF and FP, "ffmpeg not installed")
class Render(unittest.TestCase):
    """Cuts a small generated video, the way a user would."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = pathlib.Path(cls.tmp.name)
        cls.video = cls.dir / "match one's.mp4"                  # a space and a quote on purpose
        subprocess.run([FF, "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=640x360:r=30:d=40",
                        "-f", "lavfi", "-i", "sine=d=40", "-c:v", "libx264", "-preset", "ultrafast",
                        "-c:a", "aac", str(cls.video)], check=True)
        ev = rally("ABA", t=3.0, gap=12.0)
        ev[1]["star"] = ev[5]["star"] = True
        cls.doc = dict(events=ev, players=dict(A="王{小}明", B="Lee"),
                       stats=dict(enabled=True, hold=1.0), highlights=dict(enabled=True, reel=True))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def seconds(self, path):
        return float(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of",
                                     "csv=p=0", str(path)], capture_output=True, text=True, check=True).stdout)

    def check(self, mod, stem):
        want = mod.plan(self.doc, {})
        self.assertAlmostEqual(self.seconds(self.dir / f"{stem}.mp4"), want["total"] + 1.0, delta=.15)
        for k, h in enumerate(want["highlights"], 1):
            self.assertAlmostEqual(self.seconds(self.dir / f"{stem}-{k}.mp4"), h["end"] - h["start"], delta=.15)
        self.assertTrue((self.dir / f"{stem}-highlights.mp4").exists())

    def test_command_line(self):
        for lang, (_, code) in CODE.items():
            with self.subTest(lang=lang):
                prog, tags = self.dir / f"tt_{lang}.py", self.dir / "tags.json"
                prog.write_text(code, encoding="utf-8")
                tags.write_text(json.dumps(self.doc), encoding="utf-8")
                r = subprocess.run([sys.executable, str(prog), str(tags), str(self.video), "-o",
                                    str(self.dir / f"cli_{lang}.mp4"), "--quality", "fast", "--encoder", "libx264"],
                                   capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(r.returncode, 0, r.stderr[-800:])
                self.check(MODS[lang], f"cli_{lang}")

    def test_from_the_page(self):
        mod = MODS["en"]
        srv = mod.ThreadingHTTPServer(("127.0.0.1", 0), mod.Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)
        mod.STATE.update(video=str(self.video), ffmpeg=FF, ffprobe=FP, job=None)

        def post(path, body):
            c = http.client.HTTPConnection("127.0.0.1", srv.server_address[1], timeout=30)
            c.request("POST" if body is not None else "GET", path, json.dumps(body) if body is not None else None)
            return json.loads(c.getresponse().read())

        d = post("/render", dict(doc=self.doc, outName="web", opt=dict(quality="fast", encoder="libx264")))
        self.assertTrue(d.get("ok"), d)
        for _ in range(600):
            s = post("/render/status", None)
            if s["state"] != "running":
                break
            time.sleep(.1)
        self.assertEqual((s["state"], s["pct"]), ("done", 100.0), s)
        self.check(mod, "web")
        self.assertEqual(json.loads((self.dir / "web.tags.json").read_text(encoding="utf-8")), self.doc)
