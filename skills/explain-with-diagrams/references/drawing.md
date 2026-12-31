# Drawing and rendering

- [Mermaid](#mermaid)
- [SVG](#svg)
- [Rendering to an image](#rendering-to-an-image)

## Mermaid

These break rendering or change the meaning:

- Quote any label containing brackets, braces, quotes, or punctuation: `A["load(id)"]`.
- In sequence diagrams, leave `;` and `#` out of messages.
- Avoid `end` as a bare word in flowchart labels. Write `End` or quote it.
- Break lines with `<br/>`. In sequence messages, keep to one short line.
- In a top-down flowchart, lines entering a subgraph run through its title. Use `LR` when boxes sit in zones.
- Notes do not wrap. Keep each line under about 40 characters and break with `<br/>`.
- Put the diagram's title in bold on the line above the code block, because not every viewer shows a title set inside it.
- Give nodes short ASCII ids and put any other language in the label.
- Not every viewer supports every diagram type. `flowchart`, `sequenceDiagram`, `stateDiagram-v2`, and `erDiagram` are the safe ones.

When the layout comes out tangled, first change direction (`LR` or `TD`), then reorder the lines, then split the diagram. Leave out styling unless a color carries meaning.

## SVG

Copy the closest file in `assets/` and change it. The sizes below are what makes those two readable.

- 1120 wide, height as needed, white background so it also works on dark pages.
- Titles 22 px, names 15 px, notes 13 px. Nothing smaller.
- A box needs about 9 px of width per Latin character of its 15 px name and 16 px per Chinese, Japanese, or Korean character, plus 24 px of padding.
- Leave at least 24 px between boxes and 40 px where a labelled line runs.
- Route lines with horizontal and vertical segments through the gaps. End each one 6 px before the box edge so the arrowhead shows.
- Draw zones and lanes first, then lines, then boxes, then labels.
- Put labels beside a line, not on it.
- Escape `&`, `<`, and `>` in text. Include a `<title>` and a `<desc>` for screen readers.
- Use only inline shapes and system fonts. Keep out scripts, external images, and web fonts, because many viewers block them.

Colors in the templates:

| Color | Meaning |
|---|---|
| Blue | Where work enters |
| Purple | Where work is done |
| Yellow | Where data or messages are kept |
| Green | Outside the system |
| Orange | Failure |
| White, dashed border | Waiting |

## Rendering to an image

Use whatever is already installed. If something is missing, put it in a scratch folder; ask before installing it on the user's machine. Do not send private diagrams to an online renderer.

Mermaid, if `mmdc` is available:

```bash
mmdc -i diagram.mmd -o diagram.png -w 1600
```

Without `mmdc`, open an HTML page that loads a local copy of `mermaid.min.js` in a headless browser and take a screenshot. Give every diagram on the page its own id.

SVG with any Chromium browser:

```bash
chrome --headless=new --disable-gpu --hide-scrollbars \
  --window-size=1120,520 --screenshot=out.png "file:///absolute/path/diagram.svg"
```

The browser may be called `chromium`, `google-chrome`, or `msedge`. On macOS it is `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`. `rsvg-convert diagram.svg -o out.png` and `magick diagram.svg out.png` also work.

If nothing can render, at least check that the SVG is valid XML: `python3 -c "import sys,xml.dom.minidom as m; m.parse(sys.argv[1])" diagram.svg`.
