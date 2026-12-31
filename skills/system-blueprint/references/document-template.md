# Document layout

```text
docs/blueprint/
  README.md          front page: one minute, overview, flow list, words
  architecture.md    neighbors, inside, where it runs
  flow-<name>.md     one for each main flow, or for a few that belong together
  data.md            tables with example rows, what one action writes, lifecycle
  threads.md         thread map, pools, who waits for whom
  interfaces.md      ways in, dependencies, ways out, settings in production
  *.svg              each beside the file that shows it, named after it
```

A small system has only `README.md`, with these parts as sections, and one or two pictures. Merge files that would be shorter than a screen. Name files in English even when the text is not.

If the project already has a place and a style for documents, use them.

[../examples/points-worker](../examples/points-worker/docs/blueprint/README.md) is a small one, with its code, and [a change to it](../examples/points-worker/docs/points-history/README.md).

## Front page

```markdown
# <System>

> Describes <commit or date>. Unmarked statements were confirmed in the code.

## In one minute
<what it does and for whom, then how it works, in one short paragraph for each flow color>

![<what the overview shows>](overview.svg)

## The flows
| Flow | What starts it | What it does | |
|---|---|---|---|
| Save activities | A message arrives | Turns it into rows that can be searched | [Main](flow-save.md) |

## Words to know
| Word | Meaning here |

## Read on
<the order for a newcomer, with one line on what each page gives>
```

## Architecture

```markdown
## Before and after it
| Who | Gives or takes | How |
## Inside
![](inside.svg)
<what each layer does, and which class to open first>
## Where it runs
```

## Data

```markdown
## Where things are kept
| Store | Holds | Kept for |
## What one <example> writes
![](tables.svg)
<why each copy exists: which question it answers>
## Finding it again
| Question | Table | Key |
## From start to end
![](lifecycle.svg)
```

## Threads

```markdown
## The patterns
![](threads.svg)
## Each flow
| Flow | Who does the work | Who waits, how long at most |
## The pools
| Pool | Threads | Line | When the line is full |
```

## Ways in, dependencies, ways out

```markdown
## Ways in
| Name | Kind | Who uses it | Flow |
## Dependencies
| Name | Used for | Limits: timeout, retries, cache |
## Ways out
| Name | What goes there | Who reads it |
## Settings
| Setting | Default in code | Production | What it changes |
```

"Way in" depends on the kind of system:

| System | Ways in | Ways out |
|---|---|---|
| Service | Requests, messages, schedules, admin actions | Responses, messages, calls, stored data |
| Web or mobile app | User actions, navigation, push, timers | Screen, API calls, local storage |
| Library or SDK | Public functions, callbacks, configuration | Return values, side effects, background work |
| Command-line tool or batch job | Commands, files, schedules | Files, exit codes, stored data |
| AI agent | User messages, tool results, triggers | Replies, tool calls, memory |

## New system or change

- A **new system** uses the same files. The front page also lists the numbers the design rests on, and `decisions.md` holds the decision table from [new-and-changed-systems.md](new-and-changed-systems.md). `data.md` also holds the contracts, each with an example payload.
- A **change** is one document in `docs/<topic>/`: today, together, afterwards, with a picture of the three, then what changes in the data, then the decisions.
