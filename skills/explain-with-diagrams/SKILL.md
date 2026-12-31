---
name: explain-with-diagrams
description: Draw diagrams that explain software, such as system overviews, request sequences, data lifecycles, state machines, concurrency lanes, table relationships, deployments, and before/after changes. Use when asked to draw, visualize, or redraw a system, flow, or mechanism (画架构图, 时序图, 流程图), or when an existing diagram is hard to follow. To document or design a whole system, use system-blueprint.
license: MIT
---

# Explain with diagrams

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

To explain a whole system, start with an overview, one sequence per important flow, and a data lifecycle. Add another type only when its question comes up.

Read the chosen type's section in [references/diagram-types.md](references/diagram-types.md) for what it must show and a starting skeleton.

If two questions compete, draw two diagrams. If a sentence or a small table answers the question just as well, use that.

## 3. Collect the facts

List every box, line, number, and condition you plan to draw, and where each comes from: a file and line, a config value, a document, or the user. Follow the real path in the code. A dependency that exists but is not used on this path does not belong on it.

Mark anything inferred or undecided as such in the diagram. Label an invented example as an example.

Done when each item has a source or a mark.

## 4. Run one concrete example through it

Pick one instance, such as order 1042 or a batch of three jobs, and use it everywhere: in the messages, the stored records, and the final state. Use the same names as the code or the design, and keep them the same across all diagrams in a set.

## 5. Draw

Use what the user or the document already uses. Otherwise the type decides, inside a Markdown document too:

- **SVG** for overviews, swimlanes, and before/after, where position carries meaning. Start from [assets/overview.svg](assets/overview.svg) or [assets/swimlane.svg](assets/swimlane.svg), save it beside the document, and embed it as an image. The SVG is its own editable source. "Write it to notes.md" is no reason to switch: the picture goes next to it. Use Mermaid for these only when the user rules out a second file, with thick lines for the main path and an orange branch for the failure.
- **Mermaid** for sequences, flowcharts, state machines, table relationships, and data lifecycles. Color the boxes by role with the classes in [references/drawing.md](references/drawing.md); a page of identical gray boxes hides what matters.

Whatever the format:

- A line says what moves along it: an action, a message, or data. "Uses" and "calls" say nothing.
- Make the main path the first thing seen: numbered and dark. In a Mermaid sequence, the numbers come from `autonumber` on the first line. Keep side links thin and gray.
- Mark the worst failure in orange at the place it happens, with a few words on what is lost.
- Show waiting, time limits, retries, and the failure exit where they happen. They are usually why the diagram was needed.
- Keep one reading direction, and one meaning for each color and line style. Never rely on color alone.
- Past about 12 boxes, or once lines cross, split it into an overview and a detail.

Read [references/drawing.md](references/drawing.md) before writing Mermaid or SVG. It covers syntax traps, layout sizes, and how to render.

## 6. Render it and look

Render to an image and view it at the size readers will see. If you cannot render or view images, check the source against the list below and tell the user it was not visually checked.

- At a glance, before reading any label, the main path and the worst failure stand out.
- An SVG has its takeaway lines under the drawing, the worst failure last and in orange.
- Text is readable and stays inside its box.
- No label sits on another label, on a zone border, or on a line it does not describe.
- No line passes through a box or a label it does not belong to, and no two lines cross where a different order or a split would avoid it.
- Following the example from start to end works, including the failure exit.
- Someone who has not read the surrounding text can say what the title says and why.
- The diagram and the text beside it agree. If the text names two ways something goes wrong, the picture shows both or says which one it leaves out.
- Across a set, the same connection has the same ends, direction, and name in every diagram. Compare the overview with each detail; this is where contradictions hide.
- Removing the diagram would cost the reader something. If not, remove it.

Fix and render again until every item passes.

## 7. Deliver

Put each diagram beside the text it supports, keep its editable source, and add at most a few lines on what the picture cannot show. State what is inferred or was not checked.
