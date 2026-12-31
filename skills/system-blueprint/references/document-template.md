# Document layout

```text
docs/blueprint/
  README.md            front page: one minute, overview, flow list, words
  01-architecture.md   neighbors, inside, where it runs
  02-flow-save.md      one for each main flow, or for a few that belong together
  03-flow-search.md
  04-data.md           tables with example rows, what one action writes, lifecycle
  05-threads.md        thread map, pools, who waits for whom
  06-interfaces.md     ways in, dependencies, ways out, settings in production
  images/
    00-overview.svg    00 is the front page
    01-inside.svg      the number of the document that shows it, then what it shows
    02-save.svg
    04-tables.svg
    04-lifecycle.svg
```

**Names.** Two digits give the reading order: the flows in the order of the flow list, the main one first, then the pages for looking things up. Use lowercase English words joined by hyphens, even when the text is in another language. A document added later takes the next free number, so that existing links keep working. Settle the list of files before you draw, because the pictures carry their numbers.

A small system has only `README.md`, with these parts as sections, and its pictures in `images/`: an overview and one per main flow. They then need no numbers. A single page written on its own starts with the version line and explains its own words. Merge files that would be shorter than a screen.

If the project already has a place and a style for documents, use them.

[../examples/points-worker](../examples/points-worker/docs/blueprint/README.md) is a small one, with its code, and [a change to it](../examples/points-worker/docs/points-history/README.md).

## Front page

```markdown
# <System>

> Describes <commit, or today's date without Git>. Unmarked statements were confirmed in the code.

## In one minute
<what it does and for whom, then how it works, in one short paragraph for each flow color>

![<what the overview shows>](images/00-overview.svg)

## The flows
| Flow | What starts it | What it does | |
|---|---|---|---|
| Save activities | A message arrives | Turns it into rows that can be searched | [Main](02-flow-save.md) |

## Words to know
| Word | Meaning here |

## Read on
<every page by its number, with one line on what it gives>
```

## Architecture

```markdown
## Before and after it
| Who | Gives or takes | How |
## Inside
![](images/01-inside.svg)
<what each layer does, and which class to open first>
## What always holds
<two to five rules the code keeps but does not say in one place, each with its reason: "Only the worker writes balances, so no lock is needed">
## Where it runs
```

## Data

```markdown
## Where things are kept
| Store | Holds | Kept for |
## What one <example> writes
![](images/04-tables.svg)
<why each copy exists: which question it answers>
## Finding it again
| Question | Table | Key |
## From start to end
![](images/04-lifecycle.svg)
```

## Threads

```markdown
## The patterns
![](images/05-threads.svg)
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

- A **new system** uses the same files. The front page also lists the numbers the design rests on, and a last page, such as `07-decisions.md`, holds the decision table from [new-and-changed-systems.md](new-and-changed-systems.md). The data page also holds the contracts, each with an example payload.
- A **change** is one document in `docs/<topic>/`: today, together, afterwards, with a picture of the three, then what changes in the data, then the decisions.
