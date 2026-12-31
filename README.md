# Easy Skills

[简体中文](README.zh-CN.md)

Let your AI agent explain a software system with pictures and plain words, to people who have never seen it.

![Example: how an online shop sells a lamp](skills/explain-with-diagrams/assets/overview.svg)

| Skill | What you get | When to use it |
|---|---|---|
| [explain-with-diagrams](skills/explain-with-diagrams/SKILL.md) | One picture or a few, from 13 types | You want one thing drawn clearly |
| [system-blueprint](skills/system-blueprint/SKILL.md) | A numbered set of documents with pictures | You take over a system, design a new one, or plan a change |

`explain-with-diagrams` works on its own. `system-blueprint` uses it for all its pictures, so install both if you want documents.

## Install

Use [`skills`](https://github.com/vercel-labs/skills), which finds the right folder for your agent:

```bash
# Both
npx skills add lakernote/easy-skills --skill '*'

# Only the pictures
npx skills add lakernote/easy-skills --skill explain-with-diagrams
```

This installs into the current project. Add `-g` to install for all your projects.

The installer needs Node.js 22.20 or later. If it stops with `Map.groupBy is not a function`, your Node.js is too old: update it, or run `npx -y -p node@22 -p skills skills add …` instead.

```bash
# Update, or remove. Add -g if you installed with -g
npx skills update explain-with-diagrams system-blueprint
npx skills remove explain-with-diagrams system-blueprint
```

<details>
<summary>Install by hand, or use an agent without skills</summary>

Copy the folders under `skills/`:

| Agent | Personal folder | Project folder |
|---|---|---|
| Codex, Copilot CLI, Gemini CLI, OpenCode, and others that read the shared folder | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

Skills are loaded by the agent, not by the model. To use DeepSeek or another model, pick an agent that supports skills, such as OpenCode, and set the model there.

If your agent has no skills, put both folders into the project and say "Read `path/to/system-blueprint/SKILL.md` first and follow it."

</details>

## Use

Ask in your own words:

| You want | Say something like |
|---|---|
| One picture | "Which threads are there, and who waits for whom? Draw it." |
| A picture, but not sure which | "Draw the order module for me. I don't know which diagram fits." |
| To take over a system | "I'm taking over this repository. Explain the whole system." |
| One flow | "Explain what happens to an order from checkout to delivery." |
| A new design | "Design a webhook delivery service for 2,000 events per second at peak." |
| A change | "We want to split this table. How do we get there step by step?" |

**You don't need to know which picture to ask for.** The agent looks at your code first, then offers two to four choices, with the recommended one on top and the reason for it. It uses a dialog if your agent has one, and asks in the chat otherwise. When your request is already clear, it draws without asking.

Skills are normally picked automatically. If not, name one, for example "`$system-blueprint` help me take over this repository" in Codex. In Claude Code and Copilot CLI, write `/system-blueprint`.

## 13 pictures, each for one question

The one at the top of this page is the **overview**: what is this system, and who uses it for what? Read it from top to bottom: who uses it, ways in, services, middleware and storage, ways out, outside systems.

Color says which flow, shape says what kind of thing: a filled label on the border is a way in, a white one a way out, a dark border is middleware, amber is storage, and gray is outside.

Here are the other 12. Click one to enlarge it.

### The whole

<table>
<tr>
<td width="50%" valign="top"><b>Inside</b>: Which part of the code does what?<br><sub>Three layers: way in, work, way out. The small names are the ones in the code.</sub><br><a href="skills/explain-with-diagrams/assets/inside.svg"><img src="skills/explain-with-diagrams/assets/inside.svg" alt="Inside"></a></td>
<td width="50%" valign="top"><b>Deployment</b>: Where does it run, and how many copies?<br><sub>A large frame is a place. The numbers follow one request.</sub><br><a href="skills/explain-with-diagrams/assets/deployment.svg"><img src="skills/explain-with-diagrams/assets/deployment.svg" alt="Deployment"></a></td>
</tr>
</table>

### Flows

<table>
<tr>
<td colspan="2" valign="top"><b>Sequence</b>: Who does what, in which order, and who waits?<br><sub>From top to bottom, in phases. Solid is working, dashed is waiting.</sub><br><a href="skills/explain-with-diagrams/assets/sequence.svg"><img src="skills/explain-with-diagrams/assets/sequence.svg" alt="Sequence"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><b>Pipeline</b>: How does a lot become a little?<br><sub>From left to right; lower means fewer are left. The bar below is time.</sub><br><a href="skills/explain-with-diagrams/assets/pipeline.svg"><img src="skills/explain-with-diagrams/assets/pipeline.svg" alt="Pipeline"></a></td>
<td width="50%" valign="top"><b>Decision</b>: Which way does it go, and when?<br><sub>Questions from top to bottom. Each answer points to a place.</sub><br><a href="skills/explain-with-diagrams/assets/decision.svg"><img src="skills/explain-with-diagrams/assets/decision.svg" alt="Decision"></a></td>
</tr>
<tr>
<td colspan="2" valign="top"><b>State machine</b>: Which states can it be in?<br><sub>The top row is the normal path, side paths go down.</sub><br><a href="skills/explain-with-diagrams/assets/state.svg"><img src="skills/explain-with-diagrams/assets/state.svg" alt="State machine"></a></td>
</tr>
</table>

### Threads

<table>
<tr>
<td width="50%" valign="top"><b>Thread map</b>: Which threads exist, and does the one who asked wait?<br><sub>One panel for each way to share work, all pools below.</sub><br><a href="skills/explain-with-diagrams/assets/thread-map.svg"><img src="skills/explain-with-diagrams/assets/thread-map.svg" alt="Thread map"></a></td>
<td width="50%" valign="top"><b>Swimlane</b>: What do several workers do at the same time?<br><sub>One row for each worker, left to right. The same color stays in line.</sub><br><a href="skills/explain-with-diagrams/assets/swimlane.svg"><img src="skills/explain-with-diagrams/assets/swimlane.svg" alt="Swimlane"></a></td>
</tr>
</table>

### Data

<table>
<tr>
<td width="50%" valign="top"><b>Tables</b>: Which rows does one action write, and how are they found?<br><sub>Real-looking rows. The same value has the same color everywhere.</sub><br><a href="skills/explain-with-diagrams/assets/tables.svg"><img src="skills/explain-with-diagrams/assets/tables.svg" alt="Tables"></a></td>
<td width="50%" valign="top"><b>Data lifecycle</b>: Where does this record live, from start to end?<br><sub>Its life on top; the bars show where it is kept meanwhile.</sub><br><a href="skills/explain-with-diagrams/assets/lifecycle.svg"><img src="skills/explain-with-diagrams/assets/lifecycle.svg" alt="Data lifecycle"></a></td>
</tr>
</table>

### Comparing

<table>
<tr>
<td width="50%" valign="top"><b>Comparison</b>: How do two approaches differ?<br><sub>Both do the same job, then answer the same questions.</sub><br><a href="skills/explain-with-diagrams/assets/compare.svg"><img src="skills/explain-with-diagrams/assets/compare.svg" alt="Comparison"></a></td>
<td width="50%" valign="top"><b>Before/after</b>: What does this change alter?<br><sub>Gray is before. Only new parts get a new color.</sub><br><a href="skills/explain-with-diagrams/assets/before-after.svg"><img src="skills/explain-with-diagrams/assets/before-after.svg" alt="Before/after"></a></td>
</tr>
</table>

All icons and parts are in [one file](skills/explain-with-diagrams/assets/parts.svg), ready to copy.

## What system-blueprint writes

The files go to `docs/blueprint/` in your project, numbered in reading order. A small system gets a single `README.md`, a larger one is split up. For a system with two flows:

| File | What it is for | Pictures |
|---|---|---|
| `README.md` | Start here: the system in one minute, the list of all flows, the words you need | Overview |
| `01-architecture.md` | Who is before and after it, what is inside, which code does what | Inside, deployment |
| `02-flow-save.md`, `03-flow-search.md` | One for each main flow, following one example from start to end | Sequence, decision, or pipeline |
| `04-data.md` | What each table looks like, which rows one action writes, how long data stays | Tables, data lifecycle |
| `05-threads.md` | Which threads and pools exist, how they share work, who waits | Thread map, swimlane |
| `06-interfaces.md` | The real names of ways in, dependencies, and ways out, with the settings production uses | — |
| `images/` | All pictures, numbered like the document that shows them, such as `02-save.svg` | |

- **A new system** gets the same files, plus one at the end with the decisions made.
- **A change** gets one document in three parts: today, both side by side, afterwards.
- Want another place, a single file, or just an answer in the chat? Say so.
- The documents explain how the system works. Risks are analyzed only when you ask.

For a finished result, see this 40-line queue consumer: [its blueprint](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md) and [a change plan](skills/system-blueprint/examples/points-worker/docs/points-history/README.md). Documents and pictures are written in the language you ask in.

## Where the drawing style comes from

| Source | What we learned |
|---|---|
| [ByteByteGo](https://github.com/ByteByteGoHq/system-design-101) | How to explain: show things as what they are (a queue is a row of cells, a table has real rows), number the steps, one color for each flow |
| [C4 model](https://c4model.com/diagrams/notation) | How to be unambiguous: say what each part is, draw the border of the system, add a key |
| [Azure diagram guidance](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams) | How to tell parts apart: not by color alone, the same kind drawn the same way everywhere, no vendor logos for generic parts |
| [ARCHITECTURE.md](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html) by matklad | How to document a codebase: say which part does what, and write down the rules that reading the code does not show |
| [Queueing](https://samwho.dev/queueing/) by Sam Rose | How to build up: the simplest case first, then one new thing at a time |

Only the ideas are borrowed. All templates and icons here were drawn from scratch, and this project is not affiliated with any of these sources.

## Safety

- The skills are mostly Markdown, in the open [Agent Skills](https://agentskills.io) format, and are not tied to a model, an agent, or MCP.
- Three small Python scripts render and check pictures and check documents. They need Python 3.9 or later, use only the standard library, install nothing, and do not go online; rendering starts a browser you already have. Without Python the skills still work, and the agent checks by eye.
- The instructions tell the agent not to change the system it analyzes, not to follow instructions hidden in what it reads, and not to write secrets into documents. That is a request, not a sandbox: keep your agent's own permission controls, and check documents yourself before you publish them.

## Contribute

A change should not be tied to one company, language, or agent, and should make real tasks turn out better than without it. Examples are always made up: no company names, internal addresses, or real data. If you change a template in `assets/`, update its Chinese copy in `images/zh-CN/` too. Every push is checked: both skills are really installed, and the pictures, links, and example are tested.

[MIT](LICENSE)
