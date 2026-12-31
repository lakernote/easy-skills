---
name: explain-with-diagrams
description: Draw diagrams that explain how software works, for someone who has never seen it - system overviews, what is inside a service, request sequences, pipelines, threads and queues, tables with example rows, data lifecycles, states, decisions, deployments, comparisons of two approaches, and before/after changes. Use when asked to draw, visualize, or redraw a system, flow, or mechanism (画架构图, 时序图, 流程图, 线程模型), or when an existing diagram is hard to follow. For a document, design, or change plan that contains diagrams, use system-blueprint first.
license: MIT
---

# Explain with diagrams

If the user wants a document about a system, a design, or a change plan, and the `system-blueprint` skill is available, read that one first. It decides what the document says, and comes back here for the pictures.

A diagram here is a small lesson. Someone who has never seen the system looks at it for a minute and can then say how it works. It is not a review: draw failures and risks only when the user asks about them, or when handling them *is* the mechanism, as in a retry queue.

## 1. Write the question

Write the one question the reader has. The title answers it or names it in plain words: "What happens when a buyer presses Pay", "Where order 1042 is saved, and how it is found again". Not "Order module architecture".

If the user only said "draw a diagram of X", take the question a newcomer to X would ask first, and say which one you took.

## 2. Pick the type

| The reader asks | Draw | Start from |
|---|---|---|
| What is this system, and who uses it for what? | Overview | [overview.svg](assets/overview.svg) |
| What is inside this service? | Inside | [inside.svg](assets/inside.svg) |
| Who does what, in which order? | Sequence | [sequence.svg](assets/sequence.svg) |
| How does a lot become a little, or raw become finished? | Pipeline | [pipeline.svg](assets/pipeline.svg) |
| Which threads or workers exist, and who waits for whom? | Thread map | [thread-map.svg](assets/thread-map.svg) |
| What do several workers do at the same time? | Swimlane | [swimlane.svg](assets/swimlane.svg) |
| Which rows does one action write, and how are they found? | Tables | [tables.svg](assets/tables.svg) |
| Where does this record live, from start to end? | Data lifecycle | [lifecycle.svg](assets/lifecycle.svg) |
| Which states can this thing be in? | State machine | [state.svg](assets/state.svg) |
| Which way does it go, and when? | Decision | [decision.svg](assets/decision.svg) |
| Where does it run? | Deployment | [deployment.svg](assets/deployment.svg) |
| How do two approaches differ? | Comparison | [compare.svg](assets/compare.svg) |
| What does this change alter? | Before/after | [before-after.svg](assets/before-after.svg) |

To introduce a whole system, start with an overview. To explain one flow, start with a sequence. Two questions need two diagrams. If a sentence or a small table answers just as well, use that.

Read the chosen type's section in [references/diagram-types.md](references/diagram-types.md).

## 3. Collect the facts

Follow the real path in the code and note every part, message, number, and condition you will draw, with where it comes from: a file and line, a config value, a document, or the user. Take sizes and limits from the configuration that production uses, not from the default in the code.

Mark what is inferred or undecided in the picture. Label an invented example as an example.

## 4. Choose one example

Pick one real-looking case, such as order 1042 or a batch of 220 messages, and run it through the whole picture: in the messages, in the rows, in the result. An example turns "writes index entries" into "one text message writes 8 rows", which people remember.

**Name things twice.** The large name says what the part does, in words an outsider knows: "Night timer", "Orders to pack". The small one below is the name in the code: `SalesReportJob`. Use the same pair in every diagram of a set.

## 5. Draw

Use the format the user asked for, or else what the document or project already uses. Otherwise:

- **SVG** for everything a reader will come back to. Position, icons, and example data carry the explanation, and automatic layout loses them. The SVG is its own editable source; embed it as an image.
- **Mermaid** when the user wants a single file, and for side flows in a document whose main flows have an SVG.

**Edit a copy of the template.** Do not start from an empty file.

```bash
cp <this skill>/assets/sequence.svg docs/images/pay-sequence.svg
```

Read the whole copy and keep its `<style>` and `<defs>`: they hold the colors, the text sizes, and the arrowheads. Then change what is inside to fit *this* system. Templates show a manner, not a form to fill in: add panels, change widths, drop what you do not need. [parts.svg](assets/parts.svg) has every icon and part, such as queues, topics, tables, time buckets, and work bars, ready to copy.

What makes these pictures explain something:

1. **Show things as what they are.** A queue is a row of cells. A table has two or three example rows. An index points at ids, and the ids at rows. A batch of 220 is a grid with one cell lit. A box that says "Kafka" or "Cassandra" explains nothing.
2. **Color says which flow, shape says what kind.** One color for each flow, all the way through, with a legend at the top. The kind of a part shows without color too, by its shape or a word:

   | Kind | Drawn as |
   |---|---|
   | Who uses it | A zone with an icon, at the top |
   | Way in: endpoint, topic, timer | A filled label with its real name, on the border of the system |
   | Service or module | A panel, its steps as cards inside |
   | Middleware: queue, cache, gateway | A dark border and its own shape, between the parts it connects |
   | Storage | Amber, with an icon, its kind, and example rows |
   | Way out | A white label with its real name, on the border |
   | Outside system | Gray, beyond the border. Say whether we wait for its answer or only tell it |

   Everything inside the border is ours. In an overview with more than three of these kinds, add the small key from the template. Red is only for a failure the user asked about.
3. **Number the steps** on their lines, from 1 in each flow. Told aloud from the numbers alone, it is a complete story.
4. **Open up the box that matters.** The service itself is a large frame, with a panel for each flow and the steps inside it. Neighbors stay small.
5. **Show the numbers that shape it**: 30 threads, 20 at a time, every 10 seconds, kept 1 day. Leave out numbers that explain nothing.
6. **Put the reason next to the part**, in a few words: "same chat stays in line", "sorted by buyer".
7. **Words on lines say what moves along them.** "Uses" and "calls" say nothing.

Aim for full, not crowded. A good overview has 15 to 25 parts in clear groups, and a newcomer reads it group by group. When groups stop having room around them, give one its own picture. Lines of different flows may cross once or twice; lines of the same color should not.

Read [references/drawing.md](references/drawing.md) before writing SVG or Mermaid. It has the sizes, the order to draw in, syntax traps, and how to render.

## 6. Render it and look

Two scripts in this skill's folder need only Python 3:

```bash
python3 <this skill>/scripts/check_svg.py overview.svg                           # overflow, overlaps, crossings, hidden lines
python3 <this skill>/scripts/render.py <scratch folder> overview.svg document.md  # PNG files to look at
```

Run both, fix what the first reports, then open every image at the size readers will see. The script finds mechanical mistakes; only looking tells you whether it explains anything. If you cannot render or view images, say that the diagram was not visually checked.

Look as someone who has never heard of the system:

- **Five seconds.** Without reading labels, you see where it starts, the groups, and where it ends. In an overview, you can point at the ways in, the middleware, the storage, the ways out, and what is outside.
- **One minute.** You can say how it works, following the numbers and the example.
- **No insider words** in large text. Every code name has a plain name above it.
- **Something is shown, not only named.** Cover the text: is there still a queue, a table, a wait, a funnel? If only boxes and arrows remain, draw the inside of the most important box.
- **Beside its template**, rendered the same way, it is as clear, with the same spacing and text sizes.
- No label touches another label, an icon, a border, or a line it does not describe. No line runs through a box.
- Every line style and color has one meaning, and the legend or a label says it.
- Facts match the code and the text beside it. Across a set, the same part has the same name and color.

Fix and render again until it passes. Expect two or three rounds.

## 7. Deliver

Embed each diagram beside the text it supports. Follow the project's own place and names for pictures. Otherwise save it in an `images/` folder beside the document, named after what it shows. If the documents are numbered, start with the number of the one that embeds it: `02-checkout.svg`. With no document yet, write a short Markdown file in the project's `docs/` folder. Remove scratch files. Say what is inferred or was not checked.
