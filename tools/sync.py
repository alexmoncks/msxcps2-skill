#!/usr/bin/env python3
"""The three languages share the scripts and the template's code and art. pt/ is the source: this copies
them to en/ and es/. With --check it only tells what differs. Texts are translated by hand."""
import filecmp, os, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OWN = {"LEIA-ME.md", "README.md", "LEEME.md", "patio.cfg"}; bad = 0
for part in ("scripts", "assets/modelo-parallax"):
    src = f"{ROOT}/pt/msxcps2/{part}"
    for d, dirs, files in os.walk(src):
        dirs[:] = [x for x in dirs if x not in ("out", "__pycache__")]
        for f in files:
            if f in OWN: continue
            rel = os.path.relpath(f"{d}/{f}", src)
            for lang in ("en", "es"):
                to = f"{ROOT}/{lang}/msxcps2/{part}/{rel}"
                if os.path.exists(to) and filecmp.cmp(f"{d}/{f}", to, False): continue
                bad += 1; print(lang, part, rel)
                if "--check" not in sys.argv: os.makedirs(os.path.dirname(to), exist_ok=True); shutil.copyfile(f"{d}/{f}", to)
print("in step" if not bad else f"{bad} files " + ("differ" if "--check" in sys.argv else "copied")); sys.exit(bool(bad) and "--check" in sys.argv)
