#!/usr/bin/env python3
"""Build the two single-file releases from src/ttcut.src.py.

    python3 build.py            write ttcut_v<version>.py and ttcut_v<version>_EN.py
    python3 build.py --check    write nothing; fail if the files on disk are out of date

The source is ttcut itself plus two kinds of bilingual marks:

    inline    ⟦中文¦English⟧         inside one line
    block     #@zh … #@en … #@end    whole lines, when the two texts wrap differently

Everything outside the marks is shared by both builds, so logic is written once.
"""
import argparse, ast, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src" / "ttcut.src.py"
LANGS = {"zh": "", "en": "_EN"}
INLINE = re.compile(r"⟦([^⟦⟧¦]*)¦([^⟦⟧¦]*)⟧")


class BuildError(Exception):
    pass


def expand(text, lang):
    """Return the source with only one language left in it."""
    out, block = [], None                       # block: None / "zh" / "en"
    for no, line in enumerate(text.split("\n"), 1):
        mark = line.strip()
        if mark in ("#@zh", "#@en", "#@end"):
            want = {"#@zh": None, "#@en": "zh", "#@end": "en"}[mark]
            if block != want:
                raise BuildError(f"line {no}: {mark} out of place")
            block = {"#@zh": "zh", "#@en": "en", "#@end": None}[mark]
            continue
        if block not in (None, lang):
            continue
        line = INLINE.sub(lambda m: m.group(1 if lang == "zh" else 2), line)
        if re.search("[⟦⟧¦]", line):
            raise BuildError(f"line {no}: unfinished ⟦…¦…⟧ mark")
        out.append(line)
    if block:
        raise BuildError(f"a #@{block} block is never closed")
    return "\n".join(out)


def version(text):
    m = re.search(r'^VERSION = "V(\d+(?:\.\d+)*)"$', text, re.M)
    if not m:
        raise BuildError('VERSION = "V…" not found in the source')
    return m.group(1)


def outputs():
    """{path: text} for every file this script owns."""
    text = SRC.read_text(encoding="utf-8")
    stem = "ttcut_v" + version(expand(text, "zh")).replace(".", "_")   # EN adds a suffix
    files = {}
    for lang, suffix in LANGS.items():
        code = expand(text, lang)
        ast.parse(code, filename=f"{stem}{suffix}.py")     # never write a file that cannot run
        files[ROOT / f"{stem}{suffix}.py"] = code
    return files


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--check", action="store_true", help="only compare, write nothing")
    args = p.parse_args()
    try:
        files = outputs()
    except (BuildError, SyntaxError) as ex:
        sys.exit(f"build failed: {ex}")
    stale = [f for f, code in files.items()
             if not f.exists() or f.read_bytes() != code.encode("utf-8")]
    if args.check:
        if stale:
            sys.exit("out of date, run build.py: " + ", ".join(f.name for f in stale))
        print("up to date")
        return
    for f in files:
        if f in stale:
            f.write_bytes(files[f].encode("utf-8"))
        print(("written   " if f in stale else "unchanged ") + f.name)


if __name__ == "__main__":
    main()
