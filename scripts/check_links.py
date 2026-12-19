#!/usr/bin/env python3
"""Перевірка відносних посилань у Markdown-файлах репозиторію.

Запуск: python3 scripts/check_links.py
"""
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Відомі биті посилання в історичних специфікаціях (тексти версій не змінюємо).
KNOWN_BROKEN = {
    ("spec/subit_infinity_spec_v6/subit_v6.13.37-39/subit_v6.13.37_readme.md", "RELEASE_NOTES.md"),
    ("spec/subit_infinity_spec_v6/subit_v6.13.37-39/subit_v6.13.38_readme.md", "RELEASE_NOTES.md"),
    ("spec/subit_infinity_spec_v6/subit_v6.14.2/subit_v6.14.2.md", "verify_alt7_affine.py"),
    ("spec/subit_infinity_spec_v6/subit_v6.14.2/subit_v6.14.2.md", "verify_alt7_affine.log"),
    ("spec/subit_infinity_spec_v6/subit_v6.14.3/subit_v6.14.3.md", "verify_alt7_affine.py"),
    ("spec/subit_infinity_spec_v6/subit_v6.14.3/subit_v6.14.3.md", "verify_alt7_affine.log"),
    ("spec/subit_infinity_spec_v6/subit_v6.14.4/subit_v6.14.4.md", "verify_alt7_affine.py"),
    ("spec/subit_infinity_spec_v6/subit_v6.14.4/subit_v6.14.4.md", "verify_alt7_affine.log"),
    ("spec/subit_infinity_spec_v6/subit_v6.14.5/subit_v6.14.5.md", "verify_alt7_affine.py"),
    ("spec/subit_infinity_spec_v6/subit_v6.14.5/subit_v6.14.5.md", "verify_alt7_affine.log"),
}

LINK_RE = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)


def main() -> int:
    checked = 0
    broken = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for name in filenames:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            try:
                text = open(path, encoding="utf-8").read()
            except OSError:
                continue
            text = FENCE_RE.sub("", text)
            for match in LINK_RE.finditer(text):
                url = match.group(1)
                if url.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_url = url.split("#")[0]
                if not target_url:
                    continue
                checked += 1
                target = os.path.normpath(
                    os.path.join(dirpath, urllib.parse.unquote(target_url))
                )
                if os.path.exists(target):
                    continue
                key = (rel, url)
                if key not in KNOWN_BROKEN:
                    broken.append(key)
    for rel, url in broken:
        print(f"BROKEN: {rel} -> {url}")
    print(f"checked {checked} links, broken {len(broken)}, known legacy {len(KNOWN_BROKEN)}")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
