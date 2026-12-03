#!/usr/bin/env python3
"""Build the demo profiles shown in the README from docs/personas/*.json.

    python docs/build_demos.py

Each persona is a fictional developer. The script copies the kit to a temp
folder, applies the persona's brand and daily items, builds with sample
activity data and copies the SVGs to docs/demo/<persona>/.
"""

import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(ROOT, "skills", "profile-readme-studio", "kit")


def merge(base, extra):
    for k, v in extra.items():
        base[k] = merge(base.get(k, {}), v) if isinstance(v, dict) and isinstance(base.get(k), dict) else v
    return base


for path in sorted(glob.glob(os.path.join(ROOT, "docs", "personas", "*.json"))):
    name = os.path.splitext(os.path.basename(path))[0]
    with open(path, encoding="utf-8") as f:
        persona = json.load(f)
    tmp = tempfile.mkdtemp()
    work = os.path.join(tmp, "profile")
    shutil.copytree(KIT, work)
    with open(os.path.join(work, "brand.json"), encoding="utf-8") as f:
        kit_brand = json.load(f)
    brand = merge(kit_brand, persona["brand"]) if persona.get("use_kit_sample") else merge(
        {k: kit_brand[k] for k in ("telemetry",)}, persona["brand"])
    with open(os.path.join(work, "brand.json"), "w", encoding="utf-8") as f:
        json.dump(brand, f, indent=2, ensure_ascii=False)
    if persona.get("daily"):
        with open(os.path.join(work, "data", "daily.json"), "w", encoding="utf-8") as f:
            json.dump(persona["daily"], f, indent=2, ensure_ascii=False)
    seed = persona["palette_seed"]
    run = lambda *a: subprocess.run([sys.executable, *a], cwd=work, check=True, capture_output=True)
    run("scripts/palette.py", seed[0], "--secondary", seed[1], "--tertiary", seed[2], "--write")
    run("scripts/build.py", "--demo", "--readme", "--preview")
    out = run("scripts/check.py").stdout.decode().strip().splitlines()[-1]
    dest = os.path.join(ROOT, "docs", "demo", name)
    shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree(os.path.join(work, "assets"), dest)
    shutil.copy(os.path.join(work, "preview.html"), os.path.join(tmp, f"{name}.html"))
    print(f"{name:6} {out}   preview: {os.path.join(work, 'preview.html')}")
