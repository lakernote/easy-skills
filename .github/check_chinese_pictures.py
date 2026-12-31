"""Every template has a Chinese copy that is the same drawing with other words."""
import re
import sys
from pathlib import Path

ENGLISH, CHINESE = Path("skills/explain-with-diagrams/assets"), Path("images/zh-CN")


def drawing(path):
    text = re.sub(r"<!--.*?-->\n?", "", path.read_text(encoding="utf-8"), flags=re.S)
    text = re.sub(r"(<(text|title|desc)\b[^>]*>)[^<]*<", r"\1<", text)
    return text.replace(' xml:lang="zh-CN"', "")


bad = {p.name for p in ENGLISH.glob("*.svg")} ^ {p.name for p in CHINESE.glob("*.svg")}
bad |= {p.name for p in CHINESE.glob("*.svg") if p.name not in bad and drawing(p) != drawing(ENGLISH / p.name)}
print(f"Different from their translation: {', '.join(sorted(bad))}" if bad else "All pictures match")
sys.exit(bool(bad))
