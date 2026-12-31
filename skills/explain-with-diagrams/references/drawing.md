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
- With `autonumber`, an arrow from a participant to itself has its number on top of its text. Use a `Note over` instead.
- Put the diagram's title in bold on the line above the code block, because not every viewer shows a title set inside it.
- Give nodes short ASCII ids and put any other language in the label.
- Not every viewer supports every diagram type. `flowchart`, `sequenceDiagram`, `stateDiagram-v2`, and `erDiagram` are the safe ones.

When the layout comes out tangled, first change direction (`LR` or `TD`), then reorder the lines, then split the diagram.

Color flowchart boxes with the same meanings as in the SVG templates. Add the classes you use, then assign them, for example `class A,W blue`. Give every subgraph the `zone` class, because its default yellow looks like stored data:

```text
classDef blue fill:#eaf2ff,stroke:#2563eb,color:#1f2937
classDef green fill:#e9f8ef,stroke:#15803d,color:#1f2937
classDef purple fill:#f3edff,stroke:#7c3aed,color:#1f2937
classDef store fill:#fff8e8,stroke:#b7791f,color:#1f2937
classDef outside fill:#f1f5f9,stroke:#64748b,color:#1f2937
classDef middle fill:#ffffff,stroke:#1f2937,stroke-width:2px,color:#1f2937
classDef zone fill:#ffffff,stroke:#1f2937,color:#1f2937
```

Show the kind by shape as well: `A(["POST /orders"])` for a way in or out, `B["Order service"]` for a service, `C[["Orders to pack<br/>queue"]]` for middleware, `D[("Shop data<br/>SQL")]` for storage, and the class `outside` for what is not ours.

To color one line, use `linkStyle 5 stroke:#2563eb,stroke-width:3px`. Lines are numbered from 0 in the order they are written, so check in the rendered image that the right one changed.

Sequence diagrams have no classes. Group the participants with `box`, as in the skeleton in [diagram-types.md](diagram-types.md#sequence), with see-through colors, so the text stays readable on light and dark pages. To set off a phase, wrap it in `rect rgba(37, 99, 235, 0.08)` … `end` and start it with a `Note over`.

## SVG

Copy the template for the type from `assets/`, and parts it lacks from `assets/parts.svg`. An icon is a `<g id="i-…">` in `<defs>` and a `<use>` where it appears; copy both.

**Plan before writing coordinates.** Write down the groups and their x, y, width, and height. Give each group the width its content needs. Then place the parts inside, and only then the lines. Lay out so that most lines are straight and short.

**Draw in this order**, because later shapes cover earlier ones: zones and frames, panels, cards, tables and icons, lines, numbers, and labels that sit on lines. A line written before the panel it enters loses its arrowhead under it.

**Sizes**

- 1120 to 1240 wide, 24 px margin, height as needed, white background so it also works on dark pages.
- Text by class: `title` 25, `head` 17, `name` 15, `item` 13.5, `note` 13, `code` 12. Nothing smaller.
- A Latin character of a 15 px name is about 8 px wide, of a 13 px note 7 px. A Chinese, Japanese, or Korean one is as wide as the text size. Add 24 px of padding.
- A card with a name, a code name, and a note is 80 to 100 px high. Lines of text are 19 px apart.
- 16 px between cards that belong together, 24 to 32 px between groups, at least 40 px where a line with a number runs.
- Lines end 4 px before the box they point at. A line that leaves through a way-out label is two paths: one without an arrowhead up to the label, one with it from there. Bend them at right angles, in the gaps.
- A number is a circle of 13 px radius on its line, at least 24 px before the arrowhead. In a tight place, put it on the corner of the card.

**Classes in every template**

| Use | Classes |
|---|---|
| Soft background of a group | `blue-soft` |
| Panel with a border | `blue-soft blue` |
| White card | `card blue` |
| Filled cell, bar, or table head | `blue-mid blue`; the one that is lit: `blue-fill blue` |
| Waiting | `wait blue` |
| The border of the system | `open ink`, with a pill `ink-fill` for its name |
| Way in, on the border | `blue-fill`, `rx="5"`, text `code mid white` |
| Way out, on the border | `card blue`, `rx="5"`, text `code mid blue-fill` |
| Middleware | `card ink` |
| Arrow | `line blue-line`; an answer: `line thin later blue-line`; happens later: `line later blue-line` |
| Line without arrow, such as a lifeline | `grid` |
| Number | circle `badge blue-fill`, text `num` |

| Color | Meaning |
|---|---|
| `blue`, `green`, `purple`, `orange` | The first, second, third, and fourth flow. Within one flow: groups that belong together |
| `amber` | Keeps data |
| `gray` | Outside, or less important |
| `red` | A failure, only when the picture is about it |

Each arrow color needs its `<marker>` in `<defs>`. When you change a flow's color, copy the marker line and change its id and fill. The checker reads the arrows from these markers.

**Also**

- Escape `&`, `<`, and `>` in text. Include a `<title>` and a `<desc>` for screen readers.
- Use only inline shapes and system fonts. Scripts, external images, and web fonts are blocked by many viewers.
- Draw simple icons for what a thing is. Do not copy product logos.

## Rendering to an image

`scripts/render.py` in this skill's folder turns SVG files, `.mmd` files, and every Mermaid block of a Markdown document into PNG files to look at. It finds the installed browser and `mmdc`, works inside most agent sandboxes, and stops anything that hangs:

```bash
python3 <this skill>/scripts/render.py <scratch folder> overview.svg document.md
```

It prints one line per diagram with the image's path, or the reason it was not rendered. A syntax error in Mermaid shows up here too. Use a scratch folder outside the project, or an ignored one inside it, and delete it afterwards. The script also uses the system's temporary folder; set `TMPDIR` if you may not write there.

Run it before you try any other tool. It opens local files with the browser's network turned off, so it is safe in work that must stay offline. Do not wrap the browser in a sandbox of your own; it will not start.

If something is missing, ask before installing it on the user's machine. Do not send private diagrams to an online renderer. The browser runs with its own protection turned off, so render only files you wrote.

**Without Python**, run the tools directly, with a limit of about 40 seconds each:

- SVG: `chrome --headless=new --disable-gpu --hide-scrollbars --window-size=1120,520 --screenshot=out.png "file:///absolute/path/diagram.svg"`. The browser may be called `chromium`, `google-chrome`, or `msedge`. `rsvg-convert` also works. ImageMagick and macOS Quick Look do not: they drop arrowheads and styles that browsers show correctly, so never change an SVG to look right in them.
- Mermaid: `mmdc -i diagram.mmd -o diagram.png -w 1100`.
- If the browser crashes at once in a sandbox, use a `chrome-headless-shell` from the Puppeteer or Playwright cache with `--single-process --no-zygote --no-sandbox --disable-gpu`. For `mmdc`, put the same `args` in a file passed with `-p`, together with `"executablePath"` and `"pipe": true`; without `pipe` it hangs.

If two attempts fail, stop and say the diagram was not visually checked. An unseen diagram has to stay closer to its template.
