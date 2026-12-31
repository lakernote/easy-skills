# New systems and changes

Every design and every change plan, however short, contains these two tables, because they are what the reader has to respond to:

```markdown
| Decision | Chosen, and why | Given up | What would change it |

| Open question | Why it matters | Recommended answer |
```

*Given up* names a real alternative and what it would have done better.

## New systems

**Get the numbers first.** Volume now and at peak, size of each item, how fast it must be, how much loss or downtime is acceptable, how long data is kept, who builds and runs it, and what it must work with. If a number is missing, assume one, mark it, and say at what value the design would have to change.

**Start with the simplest design that meets them.** Add a component only when you can name the requirement that fails without it.

**Compare real options.** For each decision that is hard to reverse, such as storage, messaging, boundaries between parts, or public contracts, give two or three options, what each costs, and one recommendation. Skip the ceremony for easily reversed choices. Record each in the decision table.

**Hand back the open questions.** List what only the user can answer, such as a policy, a budget, or a legal duty, with a recommended answer so that work can start before they reply. An assumption buried in a paragraph does not count as asked.

**Decide who may do what.** For each way in, say who is allowed, how that is checked, and what a hostile caller could try.

**Try out what you doubt.** Run a query plan, a library behavior, or a capacity estimate locally with made-up data. Report what was measured and how it differs from the real thing.

**Walk every important flow before anyone builds it.** Use the same eight questions as for an existing system. Every "we will handle that later" goes on the undecided list with an owner or a trigger.

Include the flows that designs tend to forget: setting up and removing a customer, replaying or correcting data, an operator stepping in, the first release with no data, and shutting down.

**Finish with something buildable:** contracts with example payloads, stored records with their keys, limits and timeouts as numbers, what to measure, and slices of work that each deliver something testable. Build the riskiest assumption first.

## Changes

1. **Describe today** for the affected flows only.
2. **Describe the target, and the time in between.** Draw today, both together, and afterwards in the same layout. For each of the three, say who writes, who reads, and which copy is right when they differ.
3. **Find who is affected.** Search for every reader and writer of the changed interface, message, table, setting, or file, including other repositories, reports, and scheduled jobs. List what you could not search.
4. **Check the middle state.** During a release, old and new run side by side:
   - New code meets old data. Old code meets new data.
   - Messages written by one version are read by the other.
   - Work already in progress when the change lands.
5. **Plan the order.** Each step can be released alone. For stored data and contracts, the new form is added first and the old one removed last. How the two stay equal in between is a choice; take the simplest that fits:

   | Way | Fits when | Watch for |
   |---|---|---|
   | Stop, convert, start | A pause is acceptable | The pause is as long as the conversion |
   | Readers accept both forms | Messages, files, API fields | Every reader must be updated before the first new writer |
   | Copy from the old store's change log | Two stores, and the copy may lag | Readers see old data; deletes must be copied too |
   | Write both in one transaction | Both forms are in one database | Old versions still running write only the old form |
   | Write both, in two stores | None of the above fits | One write can fail alone, so it needs a repair job and a comparison |

6. **Plan the way back.** For each step, say how to undo it, and name the point after which undoing loses data or needs a repair first.
7. **Say how you will know.** The tests for behavior that must not change, and for each step the signal that stops the rollout, as something a person can look up: a number, a query, a log line.

[A worked change](../examples/points-worker/docs/points-history/README.md) shows all seven on a small system.
