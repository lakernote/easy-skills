#!/usr/bin/env python3
"""Check a system document for what readers trip over.

Usage: python3 check_doc.py [--root PROJECT] DOCUMENT.md [MORE.md ...]

Under "fix": links, headings, and pictures that do not exist; `path:line`
references that point outside the file; code marks left open; and home folders
or keys that should not be published.
Under "consider": text, table cells, and numbered steps that are probably too
long; sequence diagrams without step numbers; and a missing overview picture.
These are hints, and the reader decides.
PROJECT is where `path:line` references start; by default the enclosing Git
repository. Uses only the standard library. Exits with 1 when something needs fixing.
"""
import argparse
import re
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote

WIDE = re.compile("[\u3040-\u9fff\uac00-\ud7af]")
LINK = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_LINK = re.compile(r"<(?:a|img)\b[^>]*?\s(?:href|src)=\"([^\"]+)\"", re.I)
REFERENCE = re.compile(r"`([\w@.+~/-]*\w\.\w+|[\w.+~-]+/[\w@.+~/-]+):(\d+)(?:\s*[-–]\s*(\d+))?`")
PRIVATE = [
    (re.compile(r"(?:/Users|/home)/(?!(?:you|user|me|name|example)\b)[\w.-]+|[A-Z]:\\Users\\[\w.-]+"), "a home folder"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY"), "a private key"),
    (re.compile(r"\b(?:gh[pousr]_\w{30,}|github_pat_\w{30,}|sk-[\w-]{30,}|AKIA[0-9A-Z]{16}|xox[abprs]-[\w-]{20,})"), "a token"),
]
TEXT_LIMIT = (120, 320)
CELL_LIMIT = (75, 180)


def plain(text):
    text = LINK.sub(lambda m: "" if m.group(1) or re.search(r"[/.]\w+[:#]L?\d|^`?[\w./-]+`?$", m.group(2)) else m.group(2), text)
    text = REFERENCE.sub("", text)
    text = re.sub(r"[（(][\s、，,;；·]*[)）]", "", text)
    return re.sub(r"[*`]|<br\s*/?>|(?<!\w)_|_(?!\w)", "", text).strip()


def too_long(text, limit):
    words = plain(text)
    wide = bool(WIDE.search(words))
    size = len(words)
    return size if size > limit[0 if wide else 1] else 0


def cells(row):
    parts = re.split(r"(?<!\\)\|", re.sub(r"`[^`]*`", lambda m: m.group().replace("|", "\\|"), row.strip()))
    return [part.strip() for part in parts[1:-1 if row.rstrip().endswith("|") else None]]


def slug(heading):
    heading = LINK.sub(lambda m: m.group(2), heading)
    kept = [c for c in heading.strip().lower() if c in " -_" or unicodedata.category(c)[0] in "LNM"]
    return "".join(kept).replace(" ", "-")


@lru_cache(None)
def anchors(path):
    found, fence = set(), ""
    for line in path.read_text(encoding="utf-8").splitlines():
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if mark:
            fence = "" if fence and mark.group(1).startswith(fence) else fence or mark.group(1)
        elif not fence:
            heading = re.match(r"#{1,6}\s+(.*?)\s*#*$", line)
            if heading:
                base = name = slug(heading.group(1))
                count = 0
                while name in found:
                    count += 1
                    name = f"{base}-{count}"
                found.add(name)
            found.update(re.findall(r"<a\s+(?:id|name)=\"([^\"]+)\"", line))
    return found


@lru_cache(None)
def line_count(path):
    return len(path.read_bytes().splitlines())


def blocks(lines):
    """Yield (line number, kind, text); wrapped lines of a paragraph or step are joined."""
    start, held, fence, body = 0, [], None, []
    for number, line in enumerate(lines + [""], 1):
        mark = re.match(r"\s*(?:>\s*)?(`{3,}|~{3,})(.*)", line)
        if fence:
            if mark and mark.group(1).startswith(fence[1]) and not mark.group(2).strip():
                yield fence[0], "code " + fence[2], "\n".join(body)
                fence, body = None, []
            else:
                body.append(line)
            continue
        text = re.sub(r"^\s*(?:>\s?)*", "", line)
        begins = bool(re.match(r"(?:[-*+]|\d+[.)])\s", text))
        alone = not text.strip() or text.startswith(("#", "|")) or bool(mark)
        if held and (begins or alone):
            yield start, "text", " ".join(held)
            held = []
        if mark:
            fence = (number, mark.group(1), mark.group(2).strip())
        elif text.startswith("|"):
            yield number, "row", text
        elif text.startswith("#"):
            yield number, "heading", text
        elif text.strip():
            start = start if held else number
            held.append(text.strip())
    if fence:
        yield fence[0], "open", ""


def check(document, root):
    found = []
    say = lambda line, message: found.append((line, "fix", message))
    hint = lambda line, message: found.append((line, "consider", message))
    text = document.read_text(encoding="utf-8")
    for line, kind, body in blocks(text.splitlines()):
        if kind == "open":
            say(line, "this code block is never closed")
        for pattern, what in PRIVATE:
            if pattern.search(body):
                say(line, f"contains {what}; take it out before sharing")
        if kind.startswith("code"):
            if kind == "code mermaid" and re.match(r"\s*(?:%%.*\n\s*)*sequenceDiagram", body) \
                    and "autonumber" not in body:
                hint(line, "sequence diagram without `autonumber`, so the text cannot point at a step")
            continue
        if kind == "text" and not re.match(r"</?[a-z]", body, re.I):
            size = too_long(re.sub(r"^(?:[-*+]|\d+[.)])\s+", "", body), TEXT_LIMIT)
            if size:
                hint(line, f"{size} characters in one paragraph or step: {plain(body)[:40]}...")
            sentences = len(re.findall(r"[。！？]|[.!?](?=\s+[A-Z])", plain(body).rstrip("。！？.!?"))) + 1
            if re.match(r"\d+[.)]\s", body) and sentences > 3:
                hint(line, f"{sentences} sentences in one step; split it, or move limits to a table: {plain(body)[:40]}...")
        if kind == "row":
            for cell in cells(body):
                size = too_long(cell, CELL_LIMIT)
                if size:
                    hint(line, f"{size} characters in one table cell: {plain(cell)[:40]}...")
        if re.sub(r"\\`", "", body).count("`") % 2:
            say(line, f"a code mark ` is left open: {body[:50]}...")
        prose = re.sub(r"(`+)(?:(?!\1).)+?\1", "", body)
        for target in [link[2] for link in LINK.findall(prose)] + HTML_LINK.findall(prose):
            if re.match(r"[a-z][\w+.-]*:", target, re.I):
                continue
            name, _, anchor = unquote(target).partition("#")
            path = (document.parent / name).resolve() if name else document
            if not path.exists():
                say(line, f"link to {target}, which does not exist")
            elif anchor and path.suffix == ".md" and anchor not in anchors(path):
                say(line, f"link to {target}, but there is no such heading")
            elif anchor and path.is_file() and re.fullmatch(r"L\d+(?:-L?\d+)?", anchor):
                if max(map(int, re.findall(r"\d+", anchor))) > line_count(path):
                    say(line, f"link to {target}, but the file has {line_count(path)} lines")
        for name, first, last in REFERENCE.findall(body):
            path = next((p for p in (root / name, document.parent / name) if p.is_file()), None)
            if not path and "/" not in name:
                continue
            if not path:
                say(line, f"`{name}:{first}` is not a file in {root.name}")
            elif int(last or first) > line_count(path) or int(last or first) < int(first):
                say(line, f"`{name}:{last or first}`, but the file has {line_count(path)} lines")
    return sorted(dict.fromkeys(found))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path)
    parser.add_argument("documents", type=Path, nargs="+")
    options = parser.parse_args()
    bad, overview = False, False
    for document in options.documents:
        document = document.resolve()
        if not document.is_file():
            print(f"{document}: not found")
            bad = True
            continue
        root = options.root or next((p for p in document.parents if (p / ".git").exists()), document.parent)
        found = check(document, root.resolve())
        overview = overview or bool(re.search(r"!\[[^\]]*\]\([^)]*\.svg\)|<img\b[^>]*\.svg\"", document.read_text(encoding="utf-8")))
        print(f"{document.name}: " + ("" if found else "ok"))
        for kind in ("fix", "consider"):
            for line, level, message in found:
                if level == kind:
                    print(f"  {kind}, line {line}: {message}")
        bad = bad or any(level == "fix" for _, level, _ in found)
    if not overview:
        print("consider: no .svg picture is embedded. That is right only if a single file was asked for.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
