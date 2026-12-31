# Easy Skills

[中文](README.zh-CN.md)

Agent skills for understanding, designing, and explaining software systems. They are Markdown instructions with a few small helper scripts, in the open [Agent Skills](https://agentskills.io) format, and need no particular model, agent, or MCP server.

| Skill | Use it to |
|---|---|
| [system-blueprint](skills/system-blueprint/SKILL.md) | Take over an existing system, design a new one, or plan a change. Goes from the whole picture down to each flow: data, who waits for whom, and where failures go. |
| [explain-with-diagrams](skills/explain-with-diagrams/SKILL.md) | Draw a diagram that answers one question, then render it and check it. Covers overviews, sequences, data lifecycles, state machines, swimlanes, and more. |

`system-blueprint` uses `explain-with-diagrams` when both are installed. Each also works alone.

![Example overview: the buyer gets an answer before the email is sent](skills/explain-with-diagrams/assets/overview.svg)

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
- "Trace what happens to an order from checkout to delivery, including failures."
- "Design a webhook delivery service for 2,000 events per second."
- "We want to split this table. What breaks, and in what order do we release it?"
- "Draw who is waiting for whom when the queue is full."

The agent normally picks the right skill by itself. If it does not, name it, for example `$system-blueprint explain this repository` in Codex.

Documents go in your project's `docs/` folder, by default `docs/blueprint/`. Say so if you want another place, a single file, or only an answer in the chat. A new system and an existing one get the same document, and you can ask for a single flow.

## What system-blueprint writes

| File | What it is for | When |
|---|---|---|
| `docs/blueprint/README.md` | The document to read first. A small system fits in this one file | By default |
| `docs/blueprint/overview.svg` | The whole system in one picture, shown in the README | By default, unless you ask for a single file |
| `docs/blueprint/<flow>.md` | One flow from start to end, such as `checkout.md` | When more than two flows are explained, or the README gets too long |
| Other `.svg` files beside them | A data lifecycle, a swimlane, and so on | When the overview and sequences leave a question open |
| `docs/<topic>/README.md` | One flow on its own, or a plan for one change | When that is all you asked for |

The document has the same sections for an old system and a new one. A section that does not apply is left out.

| Section | What it tells you |
|---|---|
| In one minute | What the system does, how it works, and the worst thing that can go wrong |
| Purpose | Who it is for, what it leaves out, and the few terms you need |
| Overview | Every way in, every dependency and what happens when it is down, and every output |
| Flows | A list of all flows, and which ones are explained here |
| Each important flow | One real example step by step: what is saved, who waits, what a repeat does, what is left after a crash |
| Data | Where each kind of data is kept, which copy is right, and what removes it |
| Running it | Settings and their values, limits, what to watch, how to release and roll back |
| Decisions and risks | Why it was built this way, what was given up, and known risks, worst first |
| Taking it over (old systems) | What to read first, and one small safe change to start with |
| Build or release order (new systems and changes) | Steps that can each be tested; for a change, also how old and new run side by side, and how to go back |
| Unknown or undecided | What the code did not answer, or what you still have to decide |

A finished example, for a 40-line queue worker: [its blueprint](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md) and [a plan for changing it](skills/system-blueprint/examples/points-worker/docs/points-history/README.md).

## Which diagram for which question

| Diagram | Use it to find out | How to read it |
|---|---|---|
| Overview | What is in the system, and what is around it? | Each row is a way in, each column a place. Follow the numbers |
| Sequence | Who sends what to whom, in what order? | Top to bottom. Colored areas separate people, our own parts, and outside systems |
| Data lifecycle | How long does each copy live, and what removes it? | Each row is a place that keeps the data. The bar ends when the copy is removed |
| Swimlane | Who is stuck behind whom? | Each row is a worker or a queue. Solid is working, dashed is waiting |
| Flowchart | Which condition leads where? | Checks run down the left, endings are on the right, and the last column says who finds out |
| State machine | Which states can it be in, and where can it get stuck? | Rows are on track, in doubt, and ended. A double edge means final |
| Deployment | What stops when this stops? | Columns are what fails together, rows are layers. The last column has the answer |
| Before/after | What gets better, and what does it cost? | The same columns twice. Only what changes has color |
| Table relationships | How do the records belong together? | Real rows. The same key has the same color |

In all of them, orange marks the problem to watch.

The overview is at the top of this page. Sequences are drawn in Mermaid; [here is one](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md#4-add-points). Click any of the others to see it in full.

<table>
<tr>
<td width="50%"><b>Data lifecycle</b><br><a href="skills/explain-with-diagrams/assets/lifecycle.svg"><img src="skills/explain-with-diagrams/assets/lifecycle.svg" alt="Data lifecycle"></a></td>
<td width="50%"><b>Swimlane</b><br><a href="skills/explain-with-diagrams/assets/swimlane.svg"><img src="skills/explain-with-diagrams/assets/swimlane.svg" alt="Swimlane"></a></td>
</tr>
<tr>
<td width="50%"><b>Flowchart</b><br><a href="skills/explain-with-diagrams/assets/decision.svg"><img src="skills/explain-with-diagrams/assets/decision.svg" alt="Flowchart"></a></td>
<td width="50%"><b>State machine</b><br><a href="skills/explain-with-diagrams/assets/state.svg"><img src="skills/explain-with-diagrams/assets/state.svg" alt="State machine"></a></td>
</tr>
<tr>
<td width="50%"><b>Deployment</b><br><a href="skills/explain-with-diagrams/assets/deployment.svg"><img src="skills/explain-with-diagrams/assets/deployment.svg" alt="Deployment"></a></td>
<td width="50%"><b>Before/after</b><br><a href="skills/explain-with-diagrams/assets/before-after.svg"><img src="skills/explain-with-diagrams/assets/before-after.svg" alt="Before/after"></a></td>
</tr>
<tr>
<td width="50%"><b>Table relationships</b><br><a href="skills/explain-with-diagrams/assets/tables.svg"><img src="skills/explain-with-diagrams/assets/tables.svg" alt="Table relationships"></a></td>
<td></td>
</tr>
</table>

## Safety

The skills contain instructions, examples, and three small Python scripts: one renders diagrams to images, and two check the finished diagrams and documents. The scripts use only the standard library, install nothing, and make no network requests. Rendering starts a browser that is already on your machine. Everything still works without Python; the agent then checks by eye.

The instructions tell the agent to leave the system as it was, to treat what it reads as data, and to keep secrets out of what it writes. These are instructions, not a sandbox, so keep your agent's own permissions in place and review a document before you publish it.

## Contributing

Each skill lives in `skills/<name>/SKILL.md`. A change should be useful beyond one company, language, or agent, and should make a real task come out better than it does without it. Use invented examples only: no company names, internal addresses, or real data.

[MIT](LICENSE)
