# Document layout

By default everything goes in `docs/blueprint/`:

```text
docs/blueprint/
  README.md       the whole document, or its front page once it is split
  overview.svg    embedded in README.md
  <flow>.md       only when split: one per covered flow, named after what it does
```

Split when more than two flows are walked through, or when the text passes roughly 5,000 words or 8,000 Chinese characters. The front page then keeps every section except the flow walkthroughs, and links to them from the flow list.

A complete small example, with its code, is in [../examples/points-worker](../examples/points-worker/docs/blueprint/README.md). It also has [a change to that system](../examples/points-worker/docs/points-history/README.md).

If the project already has a place and style for documents, use them. When good documents already exist, link to them for reference detail such as API lists, and write only what they lack: the whole picture, the flows, and the failures. Check any statement you repeat from them against the source, and report the ones that are out of date.

## Layout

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

Use the same layout with these differences:

- **1. Purpose** also lists the numbers the design rests on: value, given or assumed, and where the design would have to change.
- **5. Data** also holds the contracts, each with an example payload.
- **6. Running it** gives planned limits, timeouts, and capacity in place of values in effect.
- **7. Decisions and risks** compares the options for each decision that is hard to reverse.
- **8. Build order** comes last: slices that can each be tested, riskiest assumption first. For a change, it is the release order, with the way back at each step.
