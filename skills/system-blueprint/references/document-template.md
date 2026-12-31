# Document layout

One Markdown file, with `overview.svg` beside it, is enough for Quick, Deep, and most Standard documents. Past roughly 5,000 words, or 8,000 Chinese characters, split it: a `README.md` holding the summary, overview, and flow list, then one file per flow.

If the project already has a place and style for documents, use them. When good documents already exist, link to them for reference detail such as API lists, and write only what they lack: the whole picture, the flows, and the failures. Check any statement you repeat from them against the source, and report the ones that are out of date.

## Standard

```markdown
# <System>

> Describes <commit, version, or date>. Unmarked statements were confirmed at the source;
> others are marked *inferred*, *unknown*, or *undecided*.

## In one minute
<what it does, and how it works in three or four sentences>

**Watch out:** <the worst thing that can go wrong, what someone would lose, and a link to the details>

## 1. Purpose
## 2. Overview
![<the point the overview makes>](overview.svg)
| Way in | Triggered by | Flow |
| Dependency | Used for | If slow or down |
| Output | Goes to | |

## 3. Flows
| Flow | Trigger | Result | Importance | Covered / short / not covered |

## 4. <one section per covered flow, laid out as in flow-questions.md>

## 5. Data
<data lifecycle diagram>
| Data | Authority | Written by | Looked up by | Removed by |
<one example record for each important kind>

## 6. Running it
| Setting | Default | In effect | Effect of changing it |
<capacity limits, what to watch, release and rollback>

## 7. Decisions and risks
| Decision | Reason | Given up |
| Risk | What the user sees | How to confirm | What to do |

## Taking it over
<existing systems only: order to learn it in, first files to read, one small safe change>

## Unknown or undecided
| Question | Why it matters | Where to look, or options with a recommendation |
```

## New system or change

Use the Standard layout with these differences:

- **1. Purpose** also lists the numbers the design rests on: value, given or assumed, and where the design would have to change.
- **5. Data** also holds the contracts, each with an example payload.
- **6. Running it** gives planned limits, timeouts, and capacity in place of values in effect.
- **7. Decisions and risks** compares the options for each decision that is hard to reverse.
- **8. Build order** comes last: slices that can each be tested, riskiest assumption first. For a change, it is the release order, with the way back at each step.

## Quick

Keep *In one minute*, the overview diagram, the flow table, and the three biggest risks. A new system or a change also keeps the decision table and *Unknown or undecided*, because those are what the reader has to respond to.

## Deep

Keep *In one minute*, a small overview that places the flow, the full flow section, the data it touches, and the unknowns. List neighbouring flows by name as *not covered*.
