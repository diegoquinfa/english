# -*- coding: utf-8 -*-
"""Comprueba que todos los enlaces relativos del temario resuelven.

    python3 tools/check_links.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK = re.compile(r"\]\(([^)#]+?)(?:#[^)]*)?\)|href=\"([^\"#]+?)(?:#[^\"]*)?\"")
SKIP = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp")


def main():
    broken = []
    files = 0
    for base, _, names in os.walk(ROOT):
        if "/.git" in base or "/node_modules" in base:
            continue
        for name in names:
            if not (name.endswith(".md") or name.endswith(".html")):
                continue
            path = os.path.join(base, name)
            files += 1
            try:
                text = open(path, encoding="utf-8").read()
            except UnicodeDecodeError:
                continue
            for m in LINK.finditer(text):
                target = m.group(1) or m.group(2)
                if not target or target.startswith(("http", "mailto:", "//", "data:")):
                    continue
                if target.lower().endswith(SKIP):
                    continue
                resolved = os.path.normpath(os.path.join(base, target))
                if not os.path.exists(resolved):
                    broken.append((os.path.relpath(path, ROOT), target))
    print(f"archivos revisados: {files} · enlaces roto: {len(broken)}")
    for src, target in broken[:40]:
        print(f"  {src} -> {target}")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
