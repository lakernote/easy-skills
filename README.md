# Easy Skills

[中文](README.zh-CN.md)

Agent skills for understanding, designing, and explaining software systems. They are Markdown instructions with a few small helper scripts, in the open [Agent Skills](https://agentskills.io) format, and need no particular model, agent, or MCP server.

| Skill | Use it to |
|---|---|
| [system-blueprint](skills/system-blueprint/SKILL.md) | Take over an existing system, design a new one, or plan a change. Goes from the whole picture down to each flow: data, who waits for whom, and where failures go. |
| [explain-with-diagrams](skills/explain-with-diagrams/SKILL.md) | Draw a diagram that answers one question, then render it and check it. Covers overviews, sequences, data lifecycles, state machines, swimlanes, and more. |

`system-blueprint` uses `explain-with-diagrams` when both are installed. Each also works alone.

![Example overview: the buyer gets an answer before the email is sent](skills/explain-with-diagrams/assets/overview.svg)

Each type has a layout of its own. Click one to see it in full; sequence diagrams use Mermaid.

<table>
<tr>
<td width="50%"><b>Data lifecycle</b>: how long does each copy live?<br><a href="skills/explain-with-diagrams/assets/lifecycle.svg"><img src="skills/explain-with-diagrams/assets/lifecycle.svg" alt="Data lifecycle"></a></td>
<td width="50%"><b>Swimlane</b>: who is stuck behind whom?<br><a href="skills/explain-with-diagrams/assets/swimlane.svg"><img src="skills/explain-with-diagrams/assets/swimlane.svg" alt="Swimlane"></a></td>
</tr>
<tr>
<td width="50%"><b>Flowchart</b>: which condition leads where?<br><a href="skills/explain-with-diagrams/assets/decision.svg"><img src="skills/explain-with-diagrams/assets/decision.svg" alt="Flowchart"></a></td>
<td width="50%"><b>State machine</b>: which state can get stuck?<br><a href="skills/explain-with-diagrams/assets/state.svg"><img src="skills/explain-with-diagrams/assets/state.svg" alt="State machine"></a></td>
</tr>
<tr>
<td width="50%"><b>Deployment</b>: what stops when this stops?<br><a href="skills/explain-with-diagrams/assets/deployment.svg"><img src="skills/explain-with-diagrams/assets/deployment.svg" alt="Deployment"></a></td>
<td width="50%"><b>Before/after</b>: what gets better, and what does it cost?<br><a href="skills/explain-with-diagrams/assets/before-after.svg"><img src="skills/explain-with-diagrams/assets/before-after.svg" alt="Before/after"></a></td>
</tr>
<tr>
<td width="50%"><b>Table relationships</b>: how do real rows fit together?<br><a href="skills/explain-with-diagrams/assets/tables.svg"><img src="skills/explain-with-diagrams/assets/tables.svg" alt="Table relationships"></a></td>
<td></td>
</tr>
</table>

See a whole result: a 40-line queue worker with [its blueprint](skills/system-blueprint/examples/points-worker/docs/blueprint/README.md) and [a plan for changing it](skills/system-blueprint/examples/points-worker/docs/points-history/README.md).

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

## Safety

The skills contain instructions, examples, and three small Python scripts: one renders diagrams to images, and two check the finished diagrams and documents. The scripts use only the standard library, install nothing, and make no network requests. Rendering starts a browser that is already on your machine. Everything still works without Python; the agent then checks by eye.

The instructions tell the agent to leave the system as it was, to treat what it reads as data, and to keep secrets out of what it writes. These are instructions, not a sandbox, so keep your agent's own permissions in place and review a document before you publish it.

## Contributing

Each skill lives in `skills/<name>/SKILL.md`. A change should be useful beyond one company, language, or agent, and should make a real task come out better than it does without it. Use invented examples only: no company names, internal addresses, or real data.

[MIT](LICENSE)
