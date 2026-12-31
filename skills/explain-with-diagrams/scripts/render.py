#!/usr/bin/env python3
"""Render diagrams to PNG so they can be looked at.

Usage: python3 render.py OUTPUT_FOLDER FILE [FILE ...]

FILE is an .svg, an .mmd, or a Markdown file, whose Mermaid blocks are rendered
one by one. Uses tools that are already installed: a Chromium browser, and
`mmdc` for Mermaid. Installs nothing. The browser is started with its network
turned off, so no wrapper or extra sandbox is needed around it.
Set BROWSER_PATH or MMDC_PATH only when the right tool is not found.
Uses only the standard library. Exits with 1 when something was not rendered.
"""
import glob
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

LIMIT = 45
OFFLINE = ["--host-resolver-rules=MAP * ~NOTFOUND", "--proxy-server=127.0.0.1:9",
           "--proxy-bypass-list=<-loopback>", "--disable-background-networking",
           "--disable-component-update", "--no-first-run"]
FLAGS = ["--single-process", "--no-zygote", "--no-sandbox", "--disable-gpu"]
SHELLS = [
    "~/.cache/puppeteer/chrome-headless-shell/*/*/chrome-headless-shell*",
    "~/.cache/ms-playwright/chromium_headless_shell-*/*/*headless*shell*",
    "~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/*headless*shell*",
    "~/AppData/Local/ms-playwright/chromium_headless_shell-*/*/*headless*shell*.exe",
]
BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
]
MMDC = ["node_modules/.bin/mmdc", "~/.npm/_npx/*/node_modules/.bin/mmdc",
        "~/AppData/Local/npm-cache/_npx/*/node_modules/.bin/mmdc.cmd"]


def matches(patterns):
    for pattern in patterns:
        for path in sorted(glob.glob(os.path.expanduser(pattern)), reverse=True):
            if os.path.isfile(path) and os.access(path, os.X_OK):
                yield path


def find_browser():
    """A headless shell is preferred: it also starts inside most agent sandboxes."""
    for path in matches(SHELLS):
        return path
    # Chromium comes last: on Ubuntu, a copy without a system profile cannot start its sandbox.
    for name in ("google-chrome", "google-chrome-stable", "microsoft-edge", "msedge", "chrome",
                 "chromium", "chromium-browser"):
        if shutil.which(name):
            return shutil.which(name)
    return next(matches(BROWSERS), None)


def find_mmdc():
    return os.environ.get("MMDC_PATH") or shutil.which("mmdc") or next(matches(MMDC), None)


def run(command, target):
    """Run with a limit and stop the whole process group, so no browser is left behind."""
    target.unlink(missing_ok=True)
    group = {"start_new_session": True} if os.name == "posix" else {}
    process = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, **group)
    try:
        output = process.communicate(timeout=LIMIT)[0].decode(errors="replace")
    except subprocess.TimeoutExpired:
        output = f"no answer within {LIMIT} s"
    finally:
        if group:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):
                pass
        elif process.poll() is None:
            process.kill()
    if target.exists() and target.stat().st_size:
        return None
    lines = [line for line in output.splitlines() if line.strip()]
    errors = [line for line in lines if re.search(r"error|expect|cannot|denied|answer", line, re.I)]
    return " | ".join((errors or lines or ["no image was written"])[:3])[:400]


@contextmanager
def scratch_folder():
    folder = tempfile.mkdtemp()
    try:
        yield folder
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def svg_size(source):
    text = source.read_text(encoding="utf-8")
    box = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', text)
    return (round(float(box.group(1))), round(float(box.group(2)))) if box else (1120, 700)


def render_svg(source, target, browser, scratch):
    width, height = svg_size(source)
    page = scratch / "page.html"
    page.write_text(f'<body style="margin:0"><img src="{source.resolve().as_uri()}" '
                    f'style="display:block;width:{width}px;height:{height}px">', encoding="utf-8")
    flags = FLAGS if "headless" in os.path.basename(browser) else ["--headless=new", "--disable-gpu"]
    return run([browser, *flags, *OFFLINE, "--hide-scrollbars", "--allow-file-access-from-files",
                f"--user-data-dir={scratch / 'profile'}", f"--window-size={width},{height}",
                f"--screenshot={target}", page.as_uri()], target)


def render_mermaid(source, target, browser, mmdc, scratch):
    config = {"executablePath": browser, "args": OFFLINE}
    if "headless" in os.path.basename(browser):
        config.update(pipe=True, args=FLAGS + OFFLINE)
    settings = scratch / "puppeteer.json"
    settings.write_text(json.dumps(config), encoding="utf-8")
    return run([mmdc, "-q", "-p", str(settings), "-i", str(source), "-o", str(target),
                "-w", "1100", "-b", "white"], target)


def main():
    if len(sys.argv) < 3:
        print(__doc__.strip())
        return 2
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    chosen, mmdc = os.environ.get("BROWSER_PATH"), find_mmdc()
    browser = chosen or find_browser()
    if not browser:
        print("No Chromium browser found. Set BROWSER_PATH, or say the diagrams were not visually checked.")
        return 1
    failed = 0
    with scratch_folder() as folder:
        scratch, jobs = Path(folder), []
        for name in sys.argv[2:]:
            source = Path(name)
            if not source.is_file():
                print(f"{source} NOT RENDERED: no such file")
                failed += 1
            elif source.suffix == ".md":
                text = source.read_text(encoding="utf-8")
                blocks = re.finditer(r"^([ \t]*)```mermaid[^\n]*\n(.*?)^\1```", text, re.M | re.S)
                for count, block in enumerate(blocks, 1):
                    piece = scratch / f"{source.stem}-{count}.mmd"
                    piece.write_text(block.group(2), encoding="utf-8")
                    line = text.count("\n", 0, block.start()) + 1
                    jobs.append((piece, f"{source}:{line}"))
            else:
                jobs.append((source, str(source)))
        used = set()
        for source, origin in jobs:
            name, count = source.stem, 1
            while name in used:
                count += 1
                name = f"{source.stem}_{count}"
            used.add(name)
            target = out / f"{name}.png"
            def draw():
                if source.suffix == ".svg":
                    return render_svg(source, target, browser, scratch)
                if mmdc:
                    return render_mermaid(source, target, browser, mmdc, scratch)
                return "mmdc not found; ask before installing @mermaid-js/mermaid-cli"

            try:
                problem = draw()
            except OSError as error:
                problem = str(error)
            if problem and browser == chosen and find_browser() and (mmdc or source.suffix == ".svg"):
                browser = find_browser()
                print(f"BROWSER_PATH did not work ({problem}); using {browser}, which is started without network")
                problem = draw()
            print(f"{origin} -> {target}" if not problem else f"{origin} NOT RENDERED: {problem}")
            failed += bool(problem)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
