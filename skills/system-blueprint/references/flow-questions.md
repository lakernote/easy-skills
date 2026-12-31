# Explaining a flow

Follow one concrete example, such as order 1042, through the flow. The page answers these questions, most of them in the picture. Questions 7 and 8 are part of how it works: answer each in a sentence or a table row, as built, without judging it.

1. **What starts it?** Who or what, with an example input. How often, or how many at a time?
2. **What happens, in order?** Which part does each step, and what goes from one to the next?
3. **What is clever here?** The one mechanism that makes this flow what it is: grouping by key, two stages of search, retry in tiers, a cache in front. Explain it on its own, with its reason.
4. **What is read and written?** Which tables or messages, with the example row before and after.
5. **Who does the work, and who waits?** Which threads, how many, side by side or in line. What waits for what, and for how long at most.
6. **When does it count as done?** When is the caller answered or the message confirmed, and what continues after that?
7. **What if it does not work the first time?** The retry, fallback, or timeout as built: which cases, how often, how far apart, where it ends up.
8. **Same thing twice, or in the wrong order?** What keeps the result right.

## Know the mechanism before you explain it

Read the row when the flow uses it, and find the answers in the code and in the production settings.

| Mechanism | Find out |
|---|---|
| Queue or stream | How many are taken at once? What is kept in order, and by which key? When is a message confirmed? |
| Thread or worker pool | How many threads, how long is the line, and what happens when it is full? Who waits for the result? |
| Async or event loop | What runs side by side, and how much at a time? |
| Timeout | Does it cover the whole operation or each step? Does the work stop, or only the waiting? |
| Retry | Which errors? How often, how far apart, with what in between? How does it wait: asleep, or by pausing the source? |
| Lock or lease | What is locked, for how long, and who takes over? |
| Cache or copy | Who fills it, how old may it get, what empties it? |
| Transaction | What is saved together, and what is outside? |
| Schedule | How often, on which instance, and what does one run handle? |
| Routing | Which questions are asked, in which order, and where does each answer lead? |
| AI model call | What goes into the prompt, which tools may it use, what is checked in its answer, who approves? |

## Layout for one flow

````markdown
# Checkout

<One or two sentences: what starts it, what comes out.>

**Example:** buyer 7 pays for cart 77, 30.00.

![What happens when a buyer presses “Pay”](images/02-checkout.svg)

## Step by step

<The numbers are the ones in the picture above. If a step there needs no words, join it with its neighbor: "3 and 4".>

1. **Check.** The Order API (`CheckoutService`) looks up product 12: 8 left, 30.00.
2. **Pay.** It charges the card and waits 3 seconds at most.
3. **Save.** Order 1042 is written.

   | | Before | After |
   |---|---|---|
   | `orders` 1042 | no row | `PAID`, 30.00 |

4. **Answer.** The buyer sees “thank you”. The receipt goes on the email queue and is sent later.

## Why the cart number is the key

<The mechanism of this flow, in a few sentences, with its own small picture if it needs one.>

## Good to know

| Question | Answer |
|---|---|
| Who works | One web thread, from start to answer |
| Who waits | The buyer. The card call gets 3 s at most |
| Done when | The order is saved |
| If the card call fails | Tried once more after 1 s with the same key, then the buyer is asked to try later |
| Same cart twice | One charge: the provider knows the key |
````

A flow with several ways through, such as a query that goes to one of three stores, starts with the decision picture and then follows the most common way in detail. The other ways get a paragraph each on what differs.

## Only when the user asks what can go wrong

List the writes and sends in order. For each gap between two of them, ask what is left if the process stops there, what a repeat does if the other side did the work but the answer was lost, and what happens after an hour's pause. Report the cases with a bad ending: the exact order of events, what the user sees, who repairs it. Then draw the failure in red in a picture of its own.
