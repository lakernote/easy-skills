#!/usr/bin/env python3
"""Find layout mistakes in hand-written SVG diagrams.

Usage: python3 check_svg.py diagram.svg [more.svg ...]

Reports text that leaves its box or sits on a border, a line, or other text;
arrows that run through boxes, are covered by a box drawn later, cross, end nowhere,
or are too short to see;
numbered circles that are off their line or cover text or an arrowhead;
text that is too small; and pictures that hold too much text.
Lines without an arrowhead, such as a time grid, are left out.
Text widths are estimates, so look at the picture before changing it.
Uses only the standard library. Exits with 1 when it found something.
"""
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

MIN_FONT = 12
MAX_TEXT = 1500
ICON = 24
MAX_CROSSINGS = 2  # between flows of different colors
MERMAID = re.compile(r'aria-roledescription=|class="mermaid|id="mermaid')
SKIP = {"defs", "marker", "style", "title", "desc", "symbol", "clipPath", "mask", "pattern"}
INHERITED = ("font-size", "font-weight", "text-anchor", "stroke", "fill", "marker-end", "marker-start",
             "stroke-dasharray")
NARROW = set("iljtfrI.,:;'|!()[]{} /·-")
WIDE = set("mwMW@%—")


def number(value, default=0.0):
    match = re.match(r"\s*(-?[\d.]+(?:e-?\d+)?)", str(value or ""))
    return float(match.group(1)) if match else default


def declarations(text):
    pairs = (item.split(":", 1) for item in text.split(";") if ":" in item)
    return {key.strip(): value.strip() for key, value in pairs}


def stylesheet(root):
    rules = []
    for element in root.iter():
        if element.tag.split("}")[-1] == "style":
            css = re.sub(r"/\*.*?\*/", "", "".join(element.itertext()), flags=re.S)
            for selectors, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
                for selector in selectors.split(","):
                    rules.append((selector.strip(), declarations(body)))
    return rules


def style_of(element, tag, parent, rules):
    style = {key: parent[key] for key in INHERITED if key in parent}
    style.update({key: element.get(key) for key in INHERITED if element.get(key)})
    classes = set((element.get("class") or "").split())
    for by_class in (False, True):
        for selector, body in rules:
            match = re.fullmatch(r"(\w+)?((?:\.[\w-]+)*)", selector)
            if not match or bool(match.group(2)) != by_class:
                continue
            wanted = set(match.group(2).split(".")) - {""}
            if (not match.group(1) or match.group(1) == tag) and wanted <= classes:
                style.update(body)
    style.update(declarations(element.get("style") or ""))
    return style


def text_width(text, size, bold):
    total = 0.0
    for char in text:
        if unicodedata.east_asian_width(char) in "WF" or "\u2460" <= char <= "\u24ff":
            total += 1.0
        elif char in NARROW:
            total += 0.31
        elif char in WIDE:
            total += 0.86
        elif char.isupper():
            total += 0.67
        else:
            total += 0.55
    return total * size * (1.05 if bold else 1.0)


def path_points(data):
    tokens = re.findall(r"[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?", data)
    sizes = dict(M=2, L=2, H=1, V=1, C=6, S=4, Q=4, T=2, A=7, Z=0)
    runs, points, command, x, y, i = [], [], "M", 0.0, 0.0, 0
    while i < len(tokens):
        if tokens[i].isalpha():
            command = tokens[i]
            i += 1
        kind, relative = command.upper(), command.islower()
        if kind not in sizes:
            break
        if kind == "Z":
            if points:
                points.append(points[0])
                x, y = points[0]
            continue
        values = [float(token) for token in tokens[i:i + sizes[kind]] if not token.isalpha()]
        if len(values) < sizes[kind]:
            break
        i += sizes[kind]
        if kind == "H":
            x = values[0] + (x if relative else 0)
        elif kind == "V":
            y = values[0] + (y if relative else 0)
        else:
            x = values[-2] + (x if relative else 0)
            y = values[-1] + (y if relative else 0)
        if kind == "M":
            if len(points) > 1:
                runs.append(points)
            points = []
            command = "l" if relative else "L"
        points.append((x, y))
    if len(points) > 1:
        runs.append(points)
    return runs


class Drawing:
    def __init__(self, filename):
        self.rects, self.texts, self.lines, self.circles, self.frames, self.plain, self.notes = [], [], [], [], [], [], []
        self.icons, self.shapes, self.strokes, self.fills, self.order = [], [], [], [], 0
        root = ET.parse(filename).getroot()
        box = [number(part) for part in re.split(r"[\s,]+", (root.get("viewBox") or "").strip()) if part]
        if len(box) == 4:
            self.left, self.top, self.width, self.height = box
        else:
            self.left = self.top = 0.0
            self.width, self.height = number(root.get("width")), number(root.get("height"))
        self.rules = stylesheet(root)
        self.walk(root, {}, 0.0, 0.0)

    def walk(self, element, parent, dx, dy):
        tag = element.tag.split("}")[-1] if isinstance(element.tag, str) else ""
        if not tag or tag in SKIP:
            return
        style = style_of(element, tag, parent, self.rules)
        transform = element.get("transform") or ""
        self.order += 1
        if tag == "use":
            self.add_icon(element, transform, dx, dy)
            return
        if transform:
            move = re.fullmatch(r"\s*translate\(\s*(-?[\d.]+)(?:[\s,]+(-?[\d.]+))?\s*\)\s*", transform)
            if not move:
                self.notes.append(f"not checked: <{tag}> with transform {transform!r}")
                return
            dx, dy = dx + float(move.group(1)), dy + number(move.group(2))
        get = lambda name: number(element.get(name))
        if tag == "rect":
            x, y = get("x") + dx, get("y") + dy
            self.rects.append((x, y, x + get("width"), y + get("height")))
            if style.get("fill", "black") != "none":
                self.fills.append((self.order, self.rects[-1]))
        elif tag == "circle":
            self.circles.append((get("cx") + dx, get("cy") + dy, get("r")))
        elif tag == "text":
            self.add_text(element, style, dx, dy)
            return
        elif tag in ("path", "line", "polyline"):
            if tag == "line":
                runs = [[(get("x1"), get("y1")), (get("x2"), get("y2"))]]
            elif tag == "polyline":
                values = [float(v) for v in re.findall(r"-?[\d.]+", element.get("points") or "")]
                runs = [list(zip(values[::2], values[1::2]))]
            else:
                runs = path_points(element.get("d") or "")
            arrow = style.get("marker-end", "none") != "none"
            for run in runs:
                points = [(x + dx, y + dy) for x, y in run]
                if arrow and len(points) > 1:
                    self.lines.append(points)
                    self.strokes.append((self.order, style.get("stroke")))
                elif len(points) > 1:
                    self.plain.append(points)
                    if len(points) > 3 and points[0] == points[-1]:
                        xs, ys = zip(*points)
                        self.shapes.append((min(xs), min(ys), max(xs), max(ys)))
                if not arrow and len(points) > 4 and points[0] == points[-1] and number(style.get("stroke-dasharray")):
                    self.frames.append(points)
        for child in element:
            self.walk(child, style, dx, dy)

    def add_icon(self, element, transform, dx, dy):
        move = re.search(r"translate\(\s*(-?[\d.]+)(?:[\s,]+(-?[\d.]+))?\s*\)", transform)
        scale = re.search(r"scale\(\s*([\d.]+)", transform)
        x = dx + number(element.get("x")) + (float(move.group(1)) if move else 0)
        y = dy + number(element.get("y")) + (number(move.group(2)) if move else 0)
        size = ICON * (float(scale.group(1)) if scale else 1)
        self.icons.append((x, y, x + size, y + size))

    def add_text(self, element, style, dx, dy):
        x, y = number(element.get("x")) + dx, number(element.get("y")) + dy
        pieces = [(element.text or "", x, y, style)]
        for child in element:
            inner = style_of(child, "tspan", style, self.rules)
            content = "".join(child.itertext())
            if child.get("x") is not None or child.get("y") is not None or child.get("dy") is not None:
                x = number(child.get("x"), x - dx) + dx
                shift = child.get("dy") or "0"
                step = number(shift) * (number(inner.get("font-size"), 16) if shift.endswith("em") else 1)
                y = (number(child.get("y")) + dy if child.get("y") else y) + step
                pieces.append((content, x, y, inner))
            else:
                last = pieces[-1]
                pieces[-1] = (last[0] + content, *last[1:])
            if child.tail and child.tail.strip():
                last = pieces[-1]
                pieces[-1] = (last[0] + child.tail, *last[1:])
        for content, px, py, look in pieces:
            content = re.sub(r"\s+", " ", content).strip()
            if not content:
                continue
            size = number(look.get("font-size"), 16)
            weight = look.get("font-weight", "400")
            width = text_width(content, size, weight == "bold" or number(weight) >= 600)
            anchor = look.get("text-anchor", "start")
            start = px - {"middle": width / 2, "end": width}.get(anchor, 0)
            middle = "middle" in look.get("dominant-baseline", "") or "central" in look.get("dominant-baseline", "")
            top = py - size * (0.5 if middle else 0.8)
            self.texts.append((content, (start, top, start + width, top + size), size))


def inside(inner, outer, slack=0.0):
    return (inner[0] >= outer[0] - slack and inner[1] >= outer[1] - slack
            and inner[2] <= outer[2] + slack and inner[3] <= outer[3] + slack)


def overlap(a, b):
    return min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])


def hits(p, q, box):
    """Length of the part of segment p-q that lies inside box."""
    low, high = 0.0, 1.0
    for axis in (0, 1):
        delta = q[axis] - p[axis]
        if abs(delta) < 1e-9:
            if not box[axis] < p[axis] < box[axis + 2]:
                return 0.0
            continue
        a, b = (box[axis] - p[axis]) / delta, (box[axis + 2] - p[axis]) / delta
        low, high = max(low, min(a, b)), min(high, max(a, b))
    return max(0.0, high - low) * ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5


def shrink(box, by):
    return box[0] + by, box[1] + by, box[2] - by, box[3] - by


def distance(point, box):
    dx = max(box[0] - point[0], 0, point[0] - box[2])
    dy = max(box[1] - point[1], 0, point[1] - box[3])
    return (dx * dx + dy * dy) ** 0.5


def crossing(a, b, c, d):
    side = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return side(a, b, c) * side(a, b, d) < -1e-6 and side(c, d, a) * side(c, d, b) < -1e-6


def check(filename):
    if MERMAID.search(open(filename, encoding="utf-8").read(4000)):
        return [], ["drawn by Mermaid, so its layout was not checked; look at the rendered picture"]
    drawing = Drawing(filename)
    found = []
    amount = sum(2 if ord(letter) > 0x2E80 else 1 for content, _, _ in drawing.texts for letter in content)
    if amount > MAX_TEXT:
        found.append(f"holds about {amount} characters of text (Chinese counts double); the fullest template has 1200. "
                     "Give the detail a picture of its own, or move it to a table below")
    canvas = (drawing.left, drawing.top, drawing.left + drawing.width, drawing.top + drawing.height)
    area = max(drawing.width * drawing.height, 1)
    rects = [r for r in drawing.rects
             if (r[2] - r[0]) * (r[3] - r[1]) < 0.95 * area and r[2] - r[0] > 14 and r[3] - r[1] > 14]
    zones = [r for r in rects if any(o != r and inside(o, r) and o[3] - o[1] > 30 for o in rects)]
    boxes = [r for r in rects if r not in zones]

    names = {}
    for content, box, _ in drawing.texts:
        center = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
        for rect in boxes:
            if distance(center, rect) == 0:
                names.setdefault(rect, content)
    name = lambda rect: f'box "{names[rect]}"' if rect in names else f"box at {rect[0]:.0f},{rect[1]:.0f}"

    badges = [(x, y, r) for x, y, r in drawing.circles if 7 <= r <= 16]
    badge_texts = {box for _, box, _ in drawing.texts for x, y, r in badges
                   if abs((box[0] + box[2]) / 2 - x) < 4 and abs((box[1] + box[3]) / 2 - y) < 4}

    for content, box, size in drawing.texts:
        label = f'"{content[:40]}"'
        if size < MIN_FONT:
            found.append(f"{label} is {size:g} px; use {MIN_FONT} or more")
        if not inside(box, canvas, 1):
            found.append(f"{label} runs off the canvas")
        if box in badge_texts:
            continue
        if any(distance((x, y), shrink(box, 1)) < r - 1 for x, y, r in badges):
            found.append(f"{label} is partly covered by a circle")
        for icon in drawing.icons:
            across, down = overlap(box, shrink(icon, 1))
            if across > 2 and down > 2:
                found.append(f"{label} overlaps an icon")
        center = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
        homes = [r for r in boxes if distance(center, r) == 0]
        if homes:
            home = min(homes, key=lambda r: (r[2] - r[0]) * (r[3] - r[1]))
            spare = (home[2] - home[0]) - (box[2] - box[0])
            if box[0] < home[0] + 3 or box[2] > home[2] - 3:
                found.append(f"{label} does not fit its box: about {box[2] - box[0]:.0f} px of text "
                             f"in {home[2] - home[0]:.0f} px" + ("; move it" if spare > 12 else ""))
            if box[1] < home[1] + 2 or box[3] > home[3] - 2:
                found.append(f"{label} touches the top or bottom of its box; make the box taller or cut a line")
            continue
        for rect in boxes:
            across, down = overlap(box, rect)
            if across > 3 and down > -1.5:
                found.append(f"{label} overlaps or touches {name(rect)}")
        for zone in zones:
            across, down = overlap(box, zone)
            if across > -2 and down > 3 and not inside(box, zone, -2):
                found.append(f"{label} touches the frame of a zone; move it or widen the gap")
        if any(hits(p, q, shrink(box, -2)) > 3 for points in drawing.frames for p, q in zip(points, points[1:])):
            found.append(f"{label} touches a dashed frame; move it or widen the gap")
        for points in drawing.lines:
            core = (box[0] + 1, box[1] + 2.5, box[2] - 1, box[3] - 2.5)
            if any(hits(p, q, core) > 4 for p, q in zip(points, points[1:])):
                found.append(f"{label} has an arrow running through it")
                break

    for i, (first, a, _) in enumerate(drawing.texts):
        for second, b, _ in drawing.texts[i + 1:]:
            across, down = overlap(a, b)
            if across > 3 and down > -1.5:
                found.append(f'"{first[:30]}" and "{second[:30]}" overlap or touch')
            elif -8 < across <= 3 and down > 3.5 and not any(inside(a, r) or inside(b, r) for r in boxes):
                found.append(f'"{first[:30]}" and "{second[:30]}" run together; move them apart')

    unmarked = any(abs(q[0] - p[0]) + abs(q[1] - p[1]) > 22 for line in drawing.plain for p, q in zip(line, line[1:]))
    if len(boxes) > 2 and unmarked and not drawing.lines:
        found.append("no line has an arrow marker, so no arrow was checked; draw arrows as in the templates")

    segments = [pair for points in drawing.lines + drawing.plain for pair in zip(points, points[1:])]
    for content, box, _ in drawing.texts:
        if box in badge_texts and content.isdigit() and segments:
            middle = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
            spot = shrink((*middle, *middle), -20)
            on_edge = any(distance(middle, r) < 14 and not inside((*middle, *middle), r, -14) for r in boxes + zones)
            heads = any(11 < other[0] - middle[0] < 32 and other[1] - 10 < middle[1] < other[3] + 10
                        for _, other, _ in drawing.texts if other not in badge_texts)
            if not on_edge and not heads and not any(hits(p, q, spot) for p, q in segments):
                found.append(f"number {content} is far from every line; put it on its line, on the edge of its box, or right before its heading")

    for points, (order, _) in zip(drawing.lines, drawing.strokes):
        start, end = points[0], points[-1]
        where = f"arrow from {start[0]:.0f},{start[1]:.0f} to {end[0]:.0f},{end[1]:.0f}"
        for rect in boxes:
            length = sum(hits(p, q, shrink(rect, 3)) for p, q in zip(points, points[1:]))
            if length > 8 and distance(start, rect) > 0 and distance(end, rect) > 0:
                found.append(f"{where} runs through {name(rect)}")
            elif any(hits(p, q, shrink(rect, -3)) > 20 and hits(p, q, shrink(rect, 3)) == 0
                     for p, q in zip(points, points[1:])):
                found.append(f"{where} runs along the edge of {name(rect)}; leave a gap")
        for later, rect in drawing.fills:
            if later > order and rect[3] - rect[1] > 26:
                hidden = sum(hits(p, q, rect) for p, q in zip(points, points[1:]))
                if hidden > 5:
                    found.append(f"{where} has {hidden:.0f} px hidden under {name(rect)}, which is drawn after it; "
                                 "move the arrow further down in the file")
        length = sum(abs(q[0] - p[0]) + abs(q[1] - p[1]) for p, q in zip(points, points[1:]))
        if length < 20:
            found.append(f"{where} is only {length:.0f} px long; widen the gap between the boxes")
        for x, y, r in badges:
            if distance(end, (x, y, x, y)) < r + 8:
                found.append(f"{where} has its arrowhead hidden by the circle at {x:.0f},{y:.0f}")
        targets = [distance(end, r) for r in rects + drawing.shapes + drawing.icons] + [
            max(0.0, distance(end, (x, y, x, y)) - r) for x, y, r in drawing.circles] + [
            distance(end, box) for _, box, _ in drawing.texts]
        if rects and min(targets) > 16:
            found.append(f"{where} points at nothing; the nearest box is {min(targets):.0f} px away")

    mixed = []
    for i, first in enumerate(drawing.lines):
        for k, second in enumerate(drawing.lines[i + 1:], i + 1):
            if any(crossing(a, b, c, d) for a, b in zip(first, first[1:]) for c, d in zip(second, second[1:])):
                text = (f"arrows cross: the one from {first[0][0]:.0f},{first[0][1]:.0f} "
                        f"and the one from {second[0][0]:.0f},{second[0][1]:.0f}")
                same = drawing.strokes[i][1] == drawing.strokes[k][1]
                (found if same else mixed).append(text)
    if len(mixed) > MAX_CROSSINGS:
        found.extend(mixed)
    return list(dict.fromkeys(found)), drawing.notes


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 2
    bad = False
    for filename in sys.argv[1:]:
        try:
            found, notes = check(filename)
        except (ET.ParseError, OSError) as error:
            found, notes = [f"cannot be read: {error}"], []
        print(f"{filename}: " + (f"{len(found)} to look at" if found else "ok"))
        for line in found + notes:
            print(f"  - {line}")
        bad = bad or bool(found)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
