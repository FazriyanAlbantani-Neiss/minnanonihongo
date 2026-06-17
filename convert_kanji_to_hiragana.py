#!/usr/bin/env python3
"""
Convert all kanji (CJK) to hiragana in each bab-X/index.html.
Katakana is preserved as-is.
Flashcard vocabulary kanji (vocab[i].kanji) is kept because furigana is already shown.
"""

import re
from pathlib import Path
from pykakasi import kakasi

REPO_ROOT = Path(__file__).resolve().parent
KAKASI = kakasi()

KANJI_QUOTE_RE = re.compile(r"kanji:\s*'([^']+)'")
PLACEHOLDER_RE = re.compile(r"__KANJI_(\d+)__")
KATAKANA_RE = re.compile(r"^[\u30A0-\u30FFー]+$")


def convert_line(line: str) -> str:
    """Convert kanji to hiragana in one line while keeping katakana as-is."""
    out = []
    for item in KAKASI.convert(line):
        orig = item["orig"]
        if KATAKANA_RE.fullmatch(orig):
            out.append(orig)
        else:
            out.append(item["hira"])
    return "".join(out)


def convert_text(text: str) -> str:
    """Convert kanji to hiragana line-by-line (pykakasi has a bug with newlines)."""
    return "\n".join(convert_line(line) for line in text.split("\n"))


def process_file(path: Path) -> None:
    src = path.read_text(encoding="utf-8")

    # 1. Protect vocab kanji values: kanji:'...'
    protected = []
    def repl(m):
        protected.append(m.group(1))
        return f"kanji:'__KANJI_{len(protected)-1}__'"
    protected_src = KANJI_QUOTE_RE.sub(repl, src)

    # 2. Convert all remaining kanji (CJK) to hiragana, keep katakana.
    converted = convert_text(protected_src)

    # 3. Restore protected kanji values.
    def restore(m):
        idx = int(m.group(1))
        return protected[idx]
    final = PLACEHOLDER_RE.sub(restore, converted)

    path.write_text(final, encoding="utf-8")
    print(f"Converted: {path}")


def main():
    for html in sorted(REPO_ROOT.glob("bab-*/index.html")):
        process_file(html)


if __name__ == "__main__":
    main()
