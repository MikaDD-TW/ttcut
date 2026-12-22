"""Load both builds straight from the source, so tests never run a stale file."""
import pathlib, sys, types

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

CODE = {("en" if p.stem.endswith("_EN") else "zh"): (p, code)
        for p, code in build.outputs().items()}


def load(lang):
    path, code = CODE[lang]
    mod = types.ModuleType("ttcut_" + lang)
    mod.__file__ = str(path)
    exec(compile(code, str(path), "exec"), mod.__dict__)
    return mod


MODS = {lang: load(lang) for lang in CODE}
FMT = dict(target=11, deuce="standard", cap=12)
START = dict(games=[0, 0], points=[0, 0], scope="every")


def rally(winners, t=0.0, gap=10.0, length=4.0, serves=True):
    """'AABB' → serve/point events, one rally every `gap` seconds."""
    ev = []
    for w in winners:
        if serves:
            ev.append(dict(type="serve", t=t))
        ev.append(dict(type="point", t=t + length, winner=w))
        t += gap
    return ev
