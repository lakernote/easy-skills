---
name: explain-with-diagrams
description: Draw diagrams that explain software, such as system overviews, request sequences, data lifecycles, state machines, concurrency lanes, table relationships, deployments, and before/after changes. Use when asked to draw, visualize, or redraw a system, flow, or mechanism (画架构图, 时序图, 流程图), or when an existing diagram is hard to follow. For a document, design, or change plan that contains diagrams, use system-blueprint first.
license: MIT
---

# Explain with diagrams

If the user wants a document about a system, a design, or a change plan, and the `system-blueprint` skill is available, read that one first. It decides what the document says, and comes back here for the pictures.

One diagram answers one question. Decide the question first; the diagram type follows from it.

## 1. Write the question and its answer

Write the question the reader has, then answer it in one sentence. That sentence is the diagram's title: "One slow job holds up the whole batch", rather than "Job processing diagram".

If the user only said "draw a diagram of X", pick the question a newcomer to X would ask first and say which one you picked.

Done when the title states something a reader could disagree with or act on. A plain name is fine only for a reference map such as a table-relationship diagram.

## 2. Pick the type

| The reader asks | Draw |
|---|---|
| What is in this system, and what is around it? | Overview with one numbered path |
| Who calls whom, in what order, and where do failures go? | Sequence |
| Where does this data come from, where is it kept, when is it deleted? | Data lifecycle |
| Which condition leads where? | Flowchart |
| What states can this thing be in, and what moves it? | State machine |
| Who is working, who is waiting, and for whom? | Concurrency swimlane |
| How do these tables or records relate? | Entity relationship |
| Where does it run, and what is shared or isolated? | Deployment |
| What does this change alter? | Before/after |

To take in a whole system, start with an overview. To dig into one path, start with a sequence. Add another type only when it answers a question those leave open.

Read the chosen type's section in [references/diagram-types.md](references/diagram-types.md) for what it must show and a starting skeleton.

If two questions compete, draw two diagrams. If a sentence or a small table answers the question just as well, use that.

## 3. Collect the facts

List every box, line, number, and condition you plan to draw, and where each comes from: a file and line, a config value, a document, or the user. Follow the real path in the code. A dependency that exists but is not used on this path does not belong on it.

Mark anything inferred or undecided as such in the diagram. Label an invented example as an example.

Done when each item has a source or a mark.

## 4. Run one concrete example through it

Pick one instance, such as order 1042 or a batch of three jobs, and use it everywhere: in the messages, the stored records, and the final state.

For an overview, choose the example that travels furthest: through a person's decision or a change of permission if the system has one, through what is stored, to a finished result. The shortest question and answer is easy to draw and leaves out what makes the system worth explaining.

Name each part by what it does, in words the reader already knows. Add the code's name on a second line only when the reader will go looking for it. Keep names the same across all diagrams in a set.

## 5. Draw

Use the format the user asked for, or else what the document or project already uses. Otherwise the type decides:

- **Mermaid** for sequences, and for anything else when the user wants a single file. Group and color by role as [references/drawing.md](references/drawing.md) shows, with thick lines for the main path and orange for the failure. A page of identical gray boxes hides what matters.
- **SVG** for all the others, because their position carries meaning and automatic layout loses it. Embed the SVG in the document as an image. It is its own editable source.

  | Type | Template | Rows | Columns |
  |---|---|---|---|
  | Overview | [overview.svg](assets/overview.svg) | Channels | Places |
  | Data lifecycle | [lifecycle.svg](assets/lifecycle.svg) | Places that keep a copy | Moments |
  | Flowchart | [decision.svg](assets/decision.svg) | Checks, in order | Check, ending, who finds out |
  | State machine | [state.svg](assets/state.svg) | On track, in doubt, ended | Progress |
  | Swimlane | [swimlane.svg](assets/swimlane.svg) | Threads or workers | Time |
  | Entity relationship | [tables.svg](assets/tables.svg) | — | Parent table, then its children |
  | Deployment | [deployment.svg](assets/deployment.svg) | Layers | Zones, then what happens if it stops |
  | Before/after | [before-after.svg](assets/before-after.svg) | Versions | The same parts, then the result |

  A small one, such as a chart with two checks or a record with three states, can stay in Mermaid.

  **Edit a copy of the template.** Do not start from an empty file or write a script that draws in a style of its own: the dark row names, the spacing, and the numbers are what make these readable, and they are the first things lost.

  ```bash
  cp <this skill>/assets/lifecycle.svg docs/order-lifecycle.svg
  ```

  Read the whole copy, replace its text, then add or remove rows and columns by repeating the lines of a neighbor and shifting what follows.

**Draw less than you know.** One picture holds one example, three to six rows, and about as many words as its template. Code reading turns up far more: other kinds of records, rare branches, settings. Put those in a table under the picture, or in a second picture if they answer a question of their own. A picture that lists everything is a table with arrows.

Whatever the format:

- A line says what moves along it: an action, a message, or data. "Uses" and "calls" say nothing.
- Make the main path the first thing seen: numbered and dark. In a Mermaid sequence, the numbers come from `autonumber` on the first line. Keep other paths thinner and gray, but keep them: each still ends at a box with a name.
- Mark the worst failure in orange at the place it happens, with a few words on what is lost.
- Show waiting, time limits, retries, and the failure exit where they happen. They are usually why the diagram was needed.
- Give every person, way in, and outside system the reader would ask about a box of its own. A decision made by a person shows that person.
- Keep one reading direction, and one meaning for each color and line style. Say what a dashed line means, then check every line against it. Never rely on color alone.
- Once lines cross, or past about 15 boxes, first rearrange the grid, then split it into an overview and a detail. Do not merge things that differ to save space.

Read [references/drawing.md](references/drawing.md) before writing Mermaid or SVG. It covers syntax traps, layout sizes, and how to render.

## 6. Render it and look

Two scripts in this skill's folder do the mechanical part. They need only Python 3; without it, do the same by hand as [references/drawing.md](references/drawing.md) describes.

```bash
python3 <this skill>/scripts/check_svg.py overview.svg                    # overflow, overlaps, crossings, too much text
python3 <this skill>/scripts/render.py <scratch folder> overview.svg document.md   # PNG files to look at
```

Run both, even if you know another tool. Fix what the first one reports, then open every image from the second at the size readers will see. The script cannot tell whether a picture is clear; that is what looking is for. If you cannot render or view images, check the source against the list below and tell the user it was not visually checked.

- Next to its template, rendered the same way, it looks like one of the family and no fuller.
- At a glance, before reading any label, the structure, the main path, and the worst failure stand out.
- The shapes answer the question, not only the words. In a data lifecycle the bars end at different moments, in a swimlane the waits are dashed, in a before/after only the changes have color.
- Told aloud from the numbers alone, the example is a complete story: who wanted what, who decided, what came out.
- The worst failure has its orange mark on the step that fails, not on the one before it, with a few words beside it. A sentence below the drawing alone does not count.
- Every row has a name and every column a heading, unless the template has none. An overview has a frame around what is ours.
- An SVG has its takeaway lines under the drawing, the worst failure last and in orange.
- The title makes a point. "X hands work to Y" fits any system; say what is special about this one.
- Text is readable and stays inside its box: a name and at most two short lines.
- No label sits on another label, on a zone border, or on a line it does not describe.
- No line passes through a box or a label it does not belong to, and no two lines cross where a different order or a split would avoid it.
- Following the example from start to end works, including the failure exit.
- Someone who has not read the surrounding text can say what the title says and why.
- The diagram and the text beside it agree. If the text names two ways something goes wrong, the picture shows both or says which one it leaves out.
- Across a set, the same connection has the same ends, direction, and name in every diagram. Compare the overview with each detail; this is where contradictions hide.
- Removing the diagram would cost the reader something. If not, remove it.

Fix and render again until every item passes.

## 7. Deliver

Put each diagram beside the text it supports. With no document or place given, save it under the project's `docs/` folder, with a short Markdown file that embeds it. Remove scratch files, keep its editable source, and add at most a few lines on what the picture cannot show. State what is inferred or was not checked.
