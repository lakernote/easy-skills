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
- Notes do not wrap. A line over one participant holds about 22 characters, or 11 Chinese ones; over two neighbors, about 40 or 20. Break with `<br/>`.
- Put the diagram's title in bold on the line above the code block, because not every viewer shows a title set inside it.
- Give nodes short ASCII ids and put any other language in the label.
- Not every viewer supports every diagram type. `flowchart`, `sequenceDiagram`, `stateDiagram-v2`, and `erDiagram` are the safe ones.

When the layout comes out tangled, first change direction (`LR` or `TD`), then reorder the lines, then split the diagram.

Color flowchart boxes by role, with the same meanings as the SVG table below. Add the classes you use, then assign them, for example `class A,W work`. Give every subgraph the `zone` class, because its default yellow looks like stored data:

```text
classDef entry fill:#d6ecff,stroke:#1f2937,color:#1f2937
classDef work fill:#e4dafc,stroke:#1f2937,color:#1f2937
classDef store fill:#fff0b8,stroke:#1f2937,color:#1f2937
classDef outside fill:#d5f2df,stroke:#1f2937,color:#1f2937
classDef failure fill:#ffdcc7,stroke:#1f2937,color:#1f2937
classDef zone fill:#f6f8fb,stroke:#9aa5b4,color:#1f2937
classDef waiting fill:#ffffff,stroke:#1f2937,stroke-dasharray:5 4,color:#1f2937
```

To make one line stand out, use `linkStyle 5 stroke:#b03a00,stroke-width:3px`. Lines are numbered from 0 in the order they are written, so check in the rendered image that the right one changed.

Sequence diagrams have no classes; leave their colors to the viewer, with one exception. Shade the messages of a failure so it is found at a glance. Keep the color see-through, so the text stays readable on light and dark pages:

```text
else no answer within 3 s
    rect rgba(255, 130, 60, 0.18)
        A->>D: insert order 1042, PAYMENT_UNKNOWN
    end
end
```

## SVG

Copy the closest file in `assets/` and change it. The sizes below are what makes those two readable.

Plan on a grid before writing coordinates. Give each zone one or two columns and each box a cell. Put the main path in one row, left to right, and what it stores or hands off in the row below. Then most lines are straight, and the rest need one bend.


- 1120 wide, height as needed, white background so it also works on dark pages.
- Titles 22 px, names 15 px, notes 13 px. Nothing smaller.
- A box needs about 9 px of width per Latin character of its 15 px name and 16 px per Chinese, Japanese, or Korean character, plus 24 px of padding.
- Leave at least 24 px between boxes and 40 px where a labelled line runs.
- Route lines with horizontal and vertical segments through the gaps. End each one 6 px before the box edge so the arrowhead shows.
- Draw zones and lanes first, then lines, then boxes, then labels.
- Put labels beside a line, not on it, and within one zone. On a line between two zones, only the number fits in the gap; put the words inside the zone it leaves, or in the box as a note.
- Main path lines are 2 px and dark `#1f2937`, side links 1.4 px and gray `#7b8794`, failure lines orange `#b03a06`.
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

Use whatever is already installed. If something is missing, put it in a scratch folder (if the system's temporary folder is not writable, use one your environment allows, and delete it afterwards); ask before installing it on the user's machine. Do not send private diagrams to an online renderer.

Mermaid, if `mmdc` is available. It may be installed without being on the path; look in `node_modules/.bin` and `~/.npm/_npx/*/node_modules/.bin`:

```bash
mmdc -i diagram.mmd -o diagram.png -w 1600
```

Without `mmdc`, open an HTML page that loads a local copy of `mermaid.min.js` in a headless browser and take a screenshot, with `--timeout=4000` so the script has time to draw. Give every diagram on the page its own id.

SVG with any Chromium browser:

```bash
chrome --headless=new --disable-gpu --hide-scrollbars \
  --window-size=1120,520 --screenshot=out.png "file:///absolute/path/diagram.svg"
```

The browser may be called `chromium`, `google-chrome`, or `msedge`. On macOS it is `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`. `rsvg-convert diagram.svg -o out.png` and `magick diagram.svg out.png` also work.

**If the browser crashes at once inside an agent's sandbox** (exit code 133 or 134, or "Permission denied" about a port or service), do not keep trying the normal browser. Look for a `chrome-headless-shell` in `~/.cache/puppeteer` or the Playwright cache (`~/.cache/ms-playwright`, on macOS `~/Library/Caches/ms-playwright`), and run it as one process:

```bash
chrome-headless-shell --single-process --no-zygote --no-sandbox --disable-gpu \
  --hide-scrollbars --user-data-dir="$(mktemp -d)" \
  --window-size=1120,520 --screenshot=out.png "file:///absolute/path/diagram.svg"
```

For `mmdc`, pass the same through `-p puppeteer.json`:

```json
{
  "executablePath": "/path/to/chrome-headless-shell",
  "pipe": true,
  "args": ["--single-process", "--no-zygote", "--no-sandbox", "--disable-gpu"]
}
```

Copy all of it. Without `"pipe": true` the command hangs instead of failing, and without `executablePath` it may start the browser that crashes. Give each attempt a limit of about 40 seconds.

`--no-sandbox` turns off the browser's own protection, so open only files you wrote.

If two more attempts fail, stop and say the diagram was not visually checked. An unseen diagram has to be simpler: at most eight boxes, one line between any two, and labels of a few words. If nothing can render, at least check that the SVG is valid XML: `python3 -c "import sys,xml.dom.minidom as m; m.parse(sys.argv[1])" diagram.svg`.
