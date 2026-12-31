# Easy Skills

[中文](README.zh-CN.md)

Agent skills for understanding, designing, and explaining software systems. They are Markdown instructions with a few small helper scripts, in the open [Agent Skills](https://agentskills.io) format, and need no particular model, agent, or MCP server.

| Skill | Use it to |
|---|---|
| [system-blueprint](skills/system-blueprint/SKILL.md) | Explain an existing system, design a new one, or plan a change. Goes from the whole picture down to each flow, with its data, threads, and settings. Pictures lead, text follows. |
| [explain-with-diagrams](skills/explain-with-diagrams/SKILL.md) | Draw a diagram that explains how something works to someone who has never seen it, then render it and look at it. Thirteen types, each with a template. |

`system-blueprint` uses `explain-with-diagrams` when both are installed. Each also works alone.

![Example overview: how an online shop sells a lamp](skills/explain-with-diagrams/assets/overview.svg)

## Install

With [`skills`](https://github.com/vercel-labs/skills), which finds the right folder for your agent:

```bash
npx skills add lakernote/easy-skills
```

Or copy the folders inside `skills/` yourself:

| Agent | Personal folder | Project folder |
|---|---|---|
| Codex, Copilot CLI, Gemini CLI, OpenCode, and others that read the shared location | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

**DeepSeek and other models:** skills are loaded by the agent, not the model. Use an agent that supports skills, such as OpenCode, and select DeepSeek as its model.

**An agent without skill support:** keep the folder in your project and say "Read `path/to/system-blueprint/SKILL.md` and follow it."

## Use

Ask in your own words:

- "I'm taking over this repository. Explain the system to me."
- "Trace what happens to an order from checkout to delivery."
- "Design a webhook delivery service for 2,000 events per second."
- "We want to split this table. How do we get there step by step?"
- "Draw which threads exist and who waits for whom."

The agent normally picks the right skill by itself. If it does not, name it, for example `$system-blueprint explain this repository` in Codex.

Documents go in your project's `docs/` folder, by default `docs/blueprint/`. Say so if you want another place, a single file, or only an answer in the chat. A new system and an existing one get the same document, and you can ask for a single flow.

## What system-blueprint writes

By default in `docs/blueprint/`. A small system gets one file with everything; a larger one is split into files numbered in reading order. With two flows, for example:

| File | What it is for | Pictures in it |
|---|---|---|
| `README.md` | Start here: the system in one minute, a list of every flow, and the words you need | Overview |
| `01-architecture.md` | Who is before and after it, what is inside, which code does what | Inside, deployment |
| `02-flow-save.md`, `03-flow-search.md` | One file for each main flow, from start to end, following one example | Sequence, decision, or pipeline |
| `04-data.md` | Tables with example rows, what one action writes, how long it is kept | Tables, data lifecycle |
| `05-threads.md` | Threads and pools, how work is shared out, who waits | Thread map, swimlane |
| `06-interfaces.md` | Real names of all ways in, dependencies, and ways out, and the settings production uses | — |
| `images/` | All pictures, each with the number of the file that shows it: `00-overview.svg`, `02-save.svg` | |

An old system and a new one get the same files; a new one also gets a last one for its decisions. A plan for a change is a single document with three stages: today, together, afterwards. Files that would be too short are merged.

The documents explain how things work. They look for risks only when you ask.

A finished example, for a 40-line queue worker: [its blueprint](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md) and [a plan for changing it](skills/system-blueprint/examples/points-worker/docs/points-history/README.md).

## Which diagram for which question

| Diagram | The question it answers | How to read it |
|---|---|---|
| Overview | What is this system, and who uses it for what? | Top to bottom: who uses it, the ways in on the border, services, middleware and storage inside, the ways out, and what is outside. One color for each flow |
| Inside | Which part of the code does what? | Three layers: way in, work, way out. The small names are the ones in the code |
| Sequence | Who does what, in which order, and who waits? | Top to bottom, in named phases. Solid is working, dashed is waiting |
| Pipeline | How does a lot become a little? | Left to right. The height is how much is left, the bar below is the time |
| Thread map | Which threads exist, and does the one who asked wait? | One box for each way of sharing out work, then a table of all pools |
| Swimlane | What do several workers do at the same time? | One lane for each worker, left to right. Same color belongs together |
| Tables | Which rows does one action write, and how are they found again? | Real rows. The same value has the same color everywhere |
| Data lifecycle | Where does this record live, from start to end? | The line on top is its life, the bars below are where it is kept |
| State machine | Which states can it be in? | The normal life runs along the top, side ways go down |
| Decision | Which way does it go, and when? | Questions run down the middle. Each answer leads to a place |
| Deployment | Where does it run, and how many copies? | Frames are places. Follow the numbers for one request |
| Comparison | How do two approaches differ? | The same task done both ways, then the same questions asked of both |
| Before/after | What does this change alter? | Gray is before. Only new parts have a new color |

The overview is at the top of this page. Click any of the others to see it in full. All icons and parts are in [one file to copy from](skills/explain-with-diagrams/assets/parts.svg).

Color says which flow. Shape says what kind of thing it is: a filled label on the border is a way in, a white one a way out, a dark box is middleware, amber is storage, and gray is outside.

<table>
<tr>
<td width="50%"><b>Inside</b><br><a href="skills/explain-with-diagrams/assets/inside.svg"><img src="skills/explain-with-diagrams/assets/inside.svg" alt="Inside"></a></td>
<td width="50%"><b>Sequence</b><br><a href="skills/explain-with-diagrams/assets/sequence.svg"><img src="skills/explain-with-diagrams/assets/sequence.svg" alt="Sequence"></a></td>
</tr>
<tr>
<td width="50%"><b>Pipeline</b><br><a href="skills/explain-with-diagrams/assets/pipeline.svg"><img src="skills/explain-with-diagrams/assets/pipeline.svg" alt="Pipeline"></a></td>
<td width="50%"><b>Thread map</b><br><a href="skills/explain-with-diagrams/assets/thread-map.svg"><img src="skills/explain-with-diagrams/assets/thread-map.svg" alt="Thread map"></a></td>
</tr>
<tr>
<td width="50%"><b>Swimlane</b><br><a href="skills/explain-with-diagrams/assets/swimlane.svg"><img src="skills/explain-with-diagrams/assets/swimlane.svg" alt="Swimlane"></a></td>
<td width="50%"><b>Tables</b><br><a href="skills/explain-with-diagrams/assets/tables.svg"><img src="skills/explain-with-diagrams/assets/tables.svg" alt="Tables"></a></td>
</tr>
<tr>
<td width="50%"><b>Data lifecycle</b><br><a href="skills/explain-with-diagrams/assets/lifecycle.svg"><img src="skills/explain-with-diagrams/assets/lifecycle.svg" alt="Data lifecycle"></a></td>
<td width="50%"><b>State machine</b><br><a href="skills/explain-with-diagrams/assets/state.svg"><img src="skills/explain-with-diagrams/assets/state.svg" alt="State machine"></a></td>
</tr>
<tr>
<td width="50%"><b>Decision</b><br><a href="skills/explain-with-diagrams/assets/decision.svg"><img src="skills/explain-with-diagrams/assets/decision.svg" alt="Decision"></a></td>
<td width="50%"><b>Deployment</b><br><a href="skills/explain-with-diagrams/assets/deployment.svg"><img src="skills/explain-with-diagrams/assets/deployment.svg" alt="Deployment"></a></td>
</tr>
<tr>
<td width="50%"><b>Comparison</b><br><a href="skills/explain-with-diagrams/assets/compare.svg"><img src="skills/explain-with-diagrams/assets/compare.svg" alt="Comparison"></a></td>
<td width="50%"><b>Before/after</b><br><a href="skills/explain-with-diagrams/assets/before-after.svg"><img src="skills/explain-with-diagrams/assets/before-after.svg" alt="Before/after"></a></td>
</tr>
</table>

## What the pictures are modeled on

| Source | What we took from it |
|---|---|
| [ByteByteGo](https://github.com/ByteByteGoHq/system-design-101) | How a picture explains: draw things as what they are, such as a queue as a row of cells and a table with real rows, number the steps, and give each flow a color |
| [C4 model](https://c4model.com/diagrams/notation) | How a picture stays clear: say what kind of thing each part is, draw the border of the system, and add a key |
| [Azure's guide to architecture diagrams](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams) | How parts are told apart: never by color alone, with the same style for the same kind everywhere, and no vendor logos for general parts |

These are ideas only. All templates and icons here are drawn from scratch, and none of the three is connected with this project.

## Safety

The skills contain instructions, examples, and three small Python scripts: one renders diagrams to images, and two check the finished diagrams and documents. The scripts use only the standard library, install nothing, and make no network requests. Rendering starts a browser that is already on your machine. Everything still works without Python; the agent then checks by eye.

The instructions tell the agent to leave the system as it was, to treat what it reads as data, and to keep secrets out of what it writes. These are instructions, not a sandbox, so keep your agent's own permissions in place and review a document before you publish it.

## Contributing

Each skill lives in `skills/<name>/SKILL.md`. A change should be useful beyond one company, language, or agent, and should make a real task come out better than it does without it. Use invented examples only: no company names, internal addresses, or real data.

[MIT](LICENSE)
