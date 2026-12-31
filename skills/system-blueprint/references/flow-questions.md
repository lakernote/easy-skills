# Walking through a flow

Follow one concrete example, such as order 1042, through all eight questions. If one does not apply, say why in a few words.

## The eight questions

1. **Trigger.** Who or what starts it? What does the input look like, with example values? How often?
2. **Steps.** Which components does it pass through, over which protocol, carrying what?
3. **Data.** What does each step read and write? Show the record before and after. Which writes succeed or fail together?
4. **Waiting.** Who waits for whom, for how long at most, and holding what: a thread, a connection, a lock, a slot? What happens to everyone else meanwhile?
5. **Success.** At what moment is the caller or sender told it worked? What is already safe by then, and what is still only in memory?
6. **Failure.** Where does each failure go? How many tries, how far apart, and what happens after the last one? Who finds out?
7. **Repeats and ordering.** What if the same input arrives twice, out of order, or twice at once? What makes that safe?
8. **Diagnosis.** Which log line, metric, or record tells you where one instance got stuck?

Questions 5 and 7 are the ones most often skipped, and most lost or duplicated work hides there.

## Break it on purpose

List the flow's writes and sends in order. Then ask, for each gap between two of them:

- The process stops here. What exists, what is missing, and does anything finish the job later?
- The call timed out, but the other side did the work. What does the retry do?
- The next step is slow for an hour. What fills up first, and who is affected?
- The old and new versions both run during a release. Can each read what the other wrote?

Report only the cases with a bad ending. Give the exact order of events that leads there.

## Look closer at these mechanisms

Read the row when the flow uses it.

| Mechanism | Check |
|---|---|
| Queue or stream | Is a message confirmed before or after the work? Per message or per batch? Does one slow message hold up others? Where do messages go after the last retry? |
| Thread or worker pool | How does it grow, how long is its queue, and what happens when both are full? Does a caller waiting on a rejected task ever return? Can tasks wait on others in the same pool? |
| Async or event loop | What blocks the loop? Are failures of un-awaited work seen by anyone? How many operations can be in flight? |
| Timeout | Does it cover the whole operation or each step? Do nested timeouts and retries add up to more than the caller waits? Does the work stop, or only the waiting? |
| Retry | Which errors are retried? Is the operation safe to repeat? Do retries at several layers multiply? |
| Lock or lease | What if the holder stalls past the expiry and then continues? |
| Cache or copy | How stale can it be? Who invalidates it? What happens when it is empty and everyone misses at once? |
| Database transaction | What is outside it, such as a message or an external call? |
| Schedule | What if a run overlaps the next, is missed, or starts on two instances? |
| Client state | What does the user see offline, on a double click, or after coming back to an old tab? |
| Outside input or address | Is it checked before use? Can a caller reach another customer's data, or make this system call an internal address? |
| AI model call | What if the output is malformed, wrong but plausible, or steered by untrusted input? Which actions need approval? What bounds cost and loops? |

## Layout for one flow

```markdown
## Flow: <name>

<sequence diagram, or a flowchart when conditions are the hard part, titled with the one thing to remember about this flow>

| Question | Answer |
|---|---|
| Trigger | |
| Waiting | |
| Success | |
| Failure | |
| Repeats and ordering | |
| Diagnosis | |

### Following <example>
<numbered steps with the data at each step>

### What can go wrong
<only the bad endings: order of events, effect, how to confirm>

### Where it lives
<path:line for existing systems, owning component for new ones>
```

The table holds six of the eight questions. The other two, steps and data, are answered by the walkthrough. The diagram shows the order, the walkthrough shows the data at each step, and the table gives the limits and rules. Say each thing in one of them; if the walkthrough would only repeat the diagram, keep just the steps where data changes.
