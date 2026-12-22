import random, unittest
from tests.common import FMT, MODS, START, rally

T = MODS["zh"]


def score(events, fmt=FMT, start=START, first=0):
    return T.fold_full(events, fmt, start, first)


def reference(winners, target, cap, first, handicap=(0, 0), every=True):
    """A second, deliberately plain scorer to check fold_full against.
    → [(server of this point, a, b, gamesA, gamesB), …]"""
    out, games, g = [], [0, 0], 0
    pts, played = list(handicap), 0
    for w in winners:
        starter = (first + g) % 2
        # the last two-serve turn ends when both sides have target-1
        srv, left = starter, None
        a, b = handicap if (every or g == 0) else (0, 0)
        turn = 0
        for past in current_game(out, g):
            a, b = past
            turn += 1
            if turn >= (1 if min(a, b) >= target - 1 else 2):
                srv, turn = 1 - srv, 0
        pts[w] += 1
        hi, lo = max(pts), min(pts)
        won = (cap is not None and hi >= cap) or (hi >= target and hi - lo >= 2)
        if won:
            games[w] += 1
        out.append((g, srv, *pts, *games))
        if won:
            g += 1
            pts = list(handicap) if every else [0, 0]
    return out


def current_game(out, g):
    return [(r[2], r[3]) for r in out if r[0] == g]


class Scoring(unittest.TestCase):
    def test_game_ends_two_clear(self):
        c = score(rally("A" * 10 + "B" * 10 + "AB" * 3 + "AA"))["cur"]
        self.assertEqual((c["a"], c["b"], c["gA"], c["gB"]), (15, 13, 1, 0))

    def test_capped_deuce(self):
        f = dict(target=11, deuce="capped", cap=12)
        c = score(rally("A" * 10 + "B" * 10 + "AB" + "A"), f)["cur"]
        self.assertEqual((c["a"], c["b"], c["gA"]), (12, 11, 1))

    def test_final_score_stays_until_next_serve(self):
        ev = rally("A" * 11)
        c = score(ev)["cur"]
        self.assertEqual((c["a"], c["b"], c["gameNo"], c["pending"]), (11, 0, 1, True))
        c = score(ev + [dict(type="serve", t=200.0)])["cur"]
        self.assertEqual((c["a"], c["b"], c["gameNo"], c["pending"]), (0, 0, 2, False))

    def test_reset_is_pulled_forward_but_not_before_the_last_point(self):
        ev = rally("A" * 11)
        last = ev[-1]["t"]
        far = T.fold_full(ev + [dict(type="serve", t=last + 20)], FMT, START, 0, 1.4)["states"][-1]
        near = T.fold_full(ev + [dict(type="serve", t=last + 1)], FMT, START, 0, 1.4)["states"][-1]
        self.assertAlmostEqual(far[0], last + 18.6)
        self.assertEqual(near[0], last)

    def test_missed_serve_tag_still_starts_the_next_game(self):
        c = score(rally("A" * 11 + "B", serves=False))["cur"]
        self.assertEqual((c["a"], c["b"], c["gA"]), (0, 1, 1))

    def test_handicap_scope(self):
        for scope, want in (("every", (0, 3)), ("first", (0, 0))):
            st = dict(games=[0, 0], points=[0, 3], scope=scope)
            c = score(rally("A" * 11) + [dict(type="serve", t=500.0)], start=st)["cur"]
            self.assertEqual((c["a"], c["b"]), want, scope)

    def test_random_matches_against_reference(self):
        rng = random.Random(26)
        for n in range(300):
            target = rng.choice((5, 7, 11, 21))
            cap = rng.choice((None, target + 1, target + 3))
            first, every = rng.randint(0, 1), rng.random() < .5
            hc = (0, 0) if rng.random() < .6 else (rng.randint(0, 3), 0)
            w = [int(rng.random() < rng.choice((.35, .5, .5, .65))) for _ in range(rng.randint(1, 120))]
            fmt = dict(target=target, deuce="capped" if cap else "standard", cap=cap or target + 1)
            st = dict(games=[0, 0], points=list(hc), scope="every" if every else "first")
            got = score(rally("AB"[x] for x in w), fmt, st, first)
            want = reference(w, target, cap, first, hc, every)
            have = [(p["gi"], p["server"], p["a"], p["b"]) for p in got["plays"]]
            self.assertEqual(have, [r[:4] for r in want], f"match {n}")
            self.assertEqual((got["cur"]["gA"], got["cur"]["gB"]), want[-1][4:], f"match {n}")

    def test_stats(self):
        s = T.match_stats(score(rally("AAABBA")), START, ["甲", "乙"])
        self.assertEqual(s["points"], [4, 2])
        self.assertEqual(s["streak"], [3, 2])
        self.assertEqual(s["served"], [4, 2])           # A A | B B | A A
        self.assertEqual(s["servedWon"], [3, 1])


class Cutting(unittest.TestCase):
    def test_simple_plan(self):
        p = T.plan(dict(events=rally("AB")), {})
        self.assertEqual([(round(a, 3), round(b, 3)) for a, b, _ in p["cuts"]], [(5.0, 8.6)])
        self.assertAlmostEqual(p["total"], p["span"] - 3.6)

    def test_nothing_to_cut_without_serves(self):
        p = T.plan(dict(events=rally("A", serves=False)), {})
        self.assertFalse(p["ok"])

    def test_random_plans_keep_every_rally(self):
        rng = random.Random(7)
        for _ in range(200):
            t, ev = rng.uniform(2, 9), []
            for _ in range(rng.randint(1, 40)):
                for _ in range(rng.choice((1, 1, 1, 2))):       # sometimes a let first
                    ev.append(dict(type="serve", t=round(t, 3)))
                    serve, t = t, t + rng.uniform(1, 6)
                ev.append(dict(type="point", t=round(t, 3), winner=rng.choice("AB")))
                t += rng.uniform(1, 25)
            p = T.plan(dict(events=ev), dict(cut_lets=rng.random() < .5))
            keeps = p["keeps"]
            self.assertAlmostEqual(sum(b - a for a, b in keeps), p["total"])
            self.assertTrue(all(a[1] < b[0] for a, b in zip(keeps, keeps[1:])))
            last = -1.0
            for e in ev:
                self.assertTrue(any(a - 1e-6 <= e["t"] <= b + 1e-6 for a, b in keeps), "a tagged moment was cut")
                out = p["src2out"](e["t"])
                self.assertGreaterEqual(out + 1e-9, last)       # the film never runs backwards
                last = out

    def test_highlight_uses_the_last_serve(self):
        ev = [dict(type="serve", t=10.0), dict(type="serve", t=20.0),
              dict(type="point", t=25.0, winner="A", star=True)]
        h, = T.build_highlights(ev, 1.5, 2.5)
        self.assertEqual((h["start"], h["end"], h["guessed"]), (18.5, 27.5, False))

    def test_highlight_without_a_serve_is_guessed(self):
        h, = T.build_highlights([dict(type="point", t=25.0, winner="A", star=True)], 1.5, 2.5)
        self.assertEqual((h["start"], h["guessed"]), (13.5, True))


class Names(unittest.TestCase):
    def test_output_name(self):
        ok = {"final": "final.mp4", " final.MP4 ": "final.mp4", "決賽 第1局": "決賽 第1局.mp4", "a.b": "a.b.mp4",
              "end. ": "end.mp4"}
        for m in MODS.values():
            for given, want in ok.items():
                self.assertEqual(m.clean_out_name(given), (want, None))
            for bad in ("", "  ", ".mp4", "a/b", "a\\b", "a:b", "-y", "con", "LPT1.x", "x" * 300, None):
                name, err = m.clean_out_name(bad)
                self.assertIsNone(name, bad)
                self.assertTrue(err)

    def test_never_overwrites_the_source_video(self):
        for m in MODS.values():
            self.assertTrue(m.out_clash("/v/game.mp4", "/v/game.mp4"))
            self.assertTrue(m.out_clash("/v/game-1.mp4", "/v/game.mp4"))
            self.assertTrue(m.out_clash("/v/game-highlights.mp4", "/v/game.mp4"))
            self.assertIsNone(m.out_clash("/v/game.mp4", "/v/game.cut.mp4"))
            self.assertIsNone(m.out_clash("/v/game-1.mp4", "/w/game.mp4"))

    def test_player_names_cannot_inject_ass_tags(self):
        self.assertEqual(T.ass_text("{\\b1}王\n"), "(/b1)王")

    def test_colour_order(self):
        self.assertEqual(T.ass_colour("#FF7A18"), "&H187AFF&")
        self.assertEqual(T.ass_colour("nonsense"), T.C_ACCENT)
