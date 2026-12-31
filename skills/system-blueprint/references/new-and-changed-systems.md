# New systems and changes

Every design and every change plan, however short, contains this table, because it is what the reader has to respond to:

```markdown
| Decision | Chosen, and why | Given up | What would change it |
```

*Given up* names a real alternative and what it would have done better. When only the user can decide, such as a policy, a budget, or a legal duty, put the answer you recommend under *Chosen*, mark it *undecided*, and ask when you deliver.

## New systems

**Get the numbers first.** Volume now and at peak, size of each item, how fast it must be, how much loss or downtime is acceptable, how long data is kept, who builds and runs it, and what it must work with. If a number is missing, assume one, mark it, and say at what value the design would have to change.

**Start with the simplest design that meets them.** Add a component only when you can name the requirement that fails without it.

**Compare real options.** For each decision that is hard to reverse, such as storage, messaging, boundaries between parts, or public contracts, give two or three options, what each costs, and one recommendation. Skip the ceremony for easily reversed choices. Record each in the decision table.

**Decide who may do what.** For each way in, say who is allowed, how that is checked, and what a hostile caller could try.

**Try out what you doubt.** Run a query plan, a library behavior, or a capacity estimate locally with made-up data. Report what was measured and how it differs from the real thing.

**Walk every main flow before anyone builds it.** Use the same questions as for an existing system, in [flow-questions.md](flow-questions.md). In a design, decide what happens when each dependency is slow or down, and write it down as part of the mechanism. Mark every "we will handle that later" as *undecided*.

Include the flows that designs tend to forget: setting up and removing a customer, replaying or correcting data, an operator stepping in, the first release with no data, and shutting down.

**Finish with something buildable:** contracts with example payloads, stored records with their keys, limits and timeouts as numbers, and what to measure.

## Changes

1. **Describe today** for the affected flows only.
2. **Describe the target, and the time in between.** Draw today, both together, and afterwards in the same layout, and put this table under the picture:

   | | Today | Together | Afterwards |
   |---|---|---|---|
   | Who writes | | | |
   | Who reads | | | |
   | Which is right if they differ | | | |
   | Move on when | | | |
   | Way back | | | |

   *Move on when* is something a person can look up: a number, a query, a log line. *Way back* names the point after which going back loses data or needs a repair first.
3. **Choose how the two stay equal.** The new form is added first and the old one removed last. Take the simplest that fits:

   | Way | Fits when | Watch for |
   |---|---|---|
   | Stop, convert, start | A pause is acceptable | The pause is as long as the conversion |
   | Readers accept both forms | Messages, files, API fields | Every reader must be updated before the first new writer |
   | Copy from the old store's change log | Two stores, and the copy may lag | Readers see old data; deletes must be copied too |
   | Write both in one transaction | Both forms are in one database | Old versions still running write only the old form |
   | Write both, in two stores | None of the above fits | One write can fail alone, so it needs a repair job and a comparison |

4. **Find who is affected.** Search for every reader and writer of the changed interface, message, table, setting, or file, including other repositories, reports, and scheduled jobs. List what you could not search as *unknown*.
5. **Check the middle state.** New code meets old data, old code meets new data, and work is in progress when the change lands. Say how each case is handled.

[A worked change](../examples/points-worker/docs/points-history/README.md) shows all five on a small system.
