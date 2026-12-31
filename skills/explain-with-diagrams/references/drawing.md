# Drawing and rendering

- [Mermaid](#mermaid)
- [SVG](#svg)
- [Rendering to an image](#rendering-to-an-image)

## Mermaid

These break rendering or change the meaning:

- Quote any label containing brackets, braces, quotes, or punctuation: `A["load(id)"]`.
- In sequence diagrams, leave `;` and `#` out of messages.
- Avoid `end` as a bare word in flowchart labels. Write `End` or quote it.
- Break lines with `<br/>`. Other HTML, such as `&nbsp;`, appears as typed. In sequence messages, keep to one short line.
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

Sequence diagrams have no classes; leave their colors to the viewer, with two exceptions. Group the participants with `box`, as in the skeleton in [diagram-types.md](diagram-types.md#sequence), and shade the messages of a failure so it is found at a glance. Keep the colors see-through, so the text stays readable on light and dark pages:

```text
else no answer within 3 s
    rect rgba(255, 120, 40, 0.3)
        A->>D: insert order 1042, PAYMENT_UNKNOWN
    end
end
```

## SVG

Copy the template for the type from `assets/` and change it. The sizes below are what makes them readable. An icon a template lacks can be copied from `overview.svg`, which has them all.

Plan on a grid before writing coordinates: write down the x of every column and the y of every row, then place boxes in cells. [diagram-types.md](diagram-types.md) says what the rows and columns are for each type. Line up the boxes of a column, and make a box tall when several rows pass through it. Then nearly every line is straight.

- 1120 wide, height as needed, white background so it also works on dark pages.
- Titles 22 to 24 px, names 15 px, notes 13 px. Nothing smaller.
- A box needs about 9 px of width per Latin character of its 15 px name and 16 px per Chinese, Japanese, or Korean character, plus 24 px of padding.
- Leave at least 24 px between boxes, and 80 to 120 px where a labelled line runs between two columns. Five columns fit like this, with the row names in x 24 to 104:

  | Column | 1 | 2 | 3 | 4 | 5 |
  |---|---|---|---|---|---|
  | x | 116 | 294 | 498 | 742 | 976 |
  | Width | 90 | 110 | 150 | 134 | 108 |

- The frame around what is ours runs in the gap, about 16 px outside the boxes. The words of a line that crosses it go on the wider side.
- For a request and its reply between the same two boxes, draw two lines at least 60 px apart, with the words above the upper one and below the lower one.
- Route lines with horizontal and vertical segments through the gaps. End each one 6 px before the box edge so the arrowhead shows.
- Keep the template's arrow markers, line classes, and numbered circles. The checker reads the arrows from the markers.
- Draw rows and zones first, then lines, then boxes, then labels.
- Numbers sit on their line, near its middle and at least 20 px from the arrowhead. For a step inside a box, or a moment in time, put the number on the edge of the box or at the top of the line that marks the moment. Words go above or below the line, two to four of them, and do not touch the frame of a zone.
- Give each box the template icon for what it is, above its name: person, chat, phone, web page, service, worker, queue, clock, card, external. Draw stored data as a cylinder. If none fits, leave the icon out. Do not copy product logos.
- Main path lines are 2 px and dark `#1f2937`, other paths 1.5 px and gray `#64748b`, failure lines and marks orange `#b03a06`.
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

`scripts/render.py` in this skill's folder turns SVG files, `.mmd` files, and every Mermaid block of a Markdown document into PNG files to look at. It finds the installed browser and `mmdc`, works inside most agent sandboxes, and stops anything that hangs:

```bash
python3 <this skill>/scripts/render.py <scratch folder> overview.svg document.md
```

It prints one line per diagram with the image's path, or the reason it was not rendered. A syntax error in Mermaid shows up here too. Use a scratch folder outside the project, or an ignored one inside it, and delete it afterwards.

Run it before you try any other tool. It opens local files with the browser's network turned off, so it is safe in work that must stay offline. Do not wrap the browser in a sandbox of your own; it will not start.

If something is missing, ask before installing it on the user's machine. Do not send private diagrams to an online renderer. The browser runs with its own protection turned off, so render only files you wrote.

**Without Python**, run the tools directly, with a limit of about 40 seconds each:

- SVG: `chrome --headless=new --disable-gpu --hide-scrollbars --window-size=1120,520 --screenshot=out.png "file:///absolute/path/diagram.svg"`. The browser may be called `chromium`, `google-chrome`, or `msedge`. `rsvg-convert` also works. ImageMagick and macOS Quick Look do not: they drop arrowheads and styles that browsers show correctly, so never change an SVG to look right in them.
- Mermaid: `mmdc -i diagram.mmd -o diagram.png -w 1100`.
- If the browser crashes at once in a sandbox, use a `chrome-headless-shell` from the Puppeteer or Playwright cache with `--single-process --no-zygote --no-sandbox --disable-gpu`. For `mmdc`, put the same `args` in a file passed with `-p`, together with `"executablePath"` and `"pipe": true`; without `pipe` it hangs.

If two attempts fail, stop and say the diagram was not visually checked. An unseen diagram has to be simpler: at most eight boxes, one line between any two, and labels of a few words.
