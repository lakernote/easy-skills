# Points worker

> Describes `worker.py`, `api.py`, and `schema.sql` in this folder. Unmarked statements were confirmed in the code; *tested* ones were run with `python3 test_worker.py`. The queue's own settings are not in the code and are marked *assumed*.

## In one minute

Buyers earn one point for every whole euro they spend. When an order is paid, the shop puts a message on a queue. A worker takes the message, adds the points to the buyer's balance, and then confirms the message so the queue can forget it. The buyer's app reads the balance through a small API.

**Watch out:** if the worker dies after adding the points but before confirming, the buyer gets the same points twice, and nothing notices. [How it happens](#if-it-stops-or-fails)

## 1. Purpose

It keeps one number per buyer: their points. It deliberately does not keep a history, so nobody can say which order gave which points, or take back points for a refund.

*Confirm* means telling the queue that a message is finished. Until then, the queue assumes the worker failed and hands the message out again.

## 2. Overview

![A crash before the message is confirmed adds the points twice](overview.svg)

| Way in | Who may use it | Flow |
|---|---|---|
| Message on the paid-orders queue | The shop. The worker trusts every message and checks nothing | Add points |
| `get_points` in the API | *Unknown*: the function does not check who is asking | Show points |

| Dependency | Used for | If slow or down |
|---|---|---|
| Paid-orders queue | Handing over work | Points arrive late. None are lost while the queue keeps its messages |
| Database | Balances | Tried again every 30 s. After 5 tries, about 2.5 minutes, orders are set aside |

The only output is the changed balance and two kinds of log line, `points added` and `parked`.

## 3. Flows

| Flow | Trigger | Result | Importance | |
|---|---|---|---|---|
| Add points | An order is paid | Balance goes up | High | [Covered](#4-add-points) |
| Show points | Buyer opens the app | Current balance, or 0 for an unknown buyer | Medium | Short: one read, changes nothing |
| Set aside a bad message | Sixth time a message is handed out | Moved aside (*parked*), one error log line | Medium | Short: nobody picks it up again |

## 4. Add points

The shop's part ends when the message is on the queue. The buyer sees the points a moment later.

**The points are saved before the message is confirmed, so a crash in between adds them twice**

```mermaid
sequenceDiagram
    autonumber
    box rgba(100, 160, 230, 0.12) Caller
        participant S as Shop
    end
    box rgba(140, 110, 220, 0.08) Ours: points service
        participant Q as Paid-orders queue
        participant W as Worker
        participant D as Balances
    end
    S->>Q: order 1042 paid, buyer 7, 30.00
    Q->>W: order 1042, first try
    W->>D: buyer 7: add 30 points
    opt worker dies before confirming
        rect rgba(255, 120, 40, 0.3)
            Q->>W: order 1042 again, after 30 s
            W->>D: buyer 7: add 30 points again
        end
    end
    W->>Q: confirm order 1042
```

### Following order 1042

1. The shop puts `{"order_id": 1042, "buyer_id": 7, "total_cents": 3000}` on the queue.
2. A worker takes the message. The queue hides it from other workers for 30 seconds (*assumed*).
3. The worker adds 30 points in one database transaction.

   | | Before | After |
   |---|---|---|
   | `balances`, buyer 7 | 100 | 130 |

4. Only if the worker died after step 3: the queue hands the message out again, because it was never confirmed.
5. The worker adds 30 points again. The balance is now 160.
6. The worker confirms the message, and the queue deletes it. On a normal day this comes straight after step 3.

### Limits and rules

| Question | Answer |
|---|---|
| Who waits | Each worker handles one message at a time. A slow database holds up everything behind it |
| Safe when | The transaction commits. The queue still has the message until it is confirmed |
| Same message twice | **Points are added twice.** Nothing remembers which orders were counted |
| Out of order | Harmless, because additions give the same total in any order |
| Where to look | Log line `points added` with the order number. Two lines for one order is the bug |

### If it stops or fails

| Where | What is left | Who fixes it | Buyer sees |
|---|---|---|---|
| **Points saved, message not confirmed** (*tested*) | Balance too high, no record of why | **Nobody** | Too many points |
| Saving takes over 30 s | The same: a second worker gets the message too (*inferred*) | Nobody | Too many points |
| Database down for under 2.5 minutes | Balance unchanged | The queue, by trying again | Points a little late |
| **Database down for longer** (*inferred*) | Good orders are set aside with the bad ones | Someone who puts them back by hand | Points missing |
| Worker paused for an hour, then continues (*inferred*) | Orders wait in the queue. One that was in hand may be added twice | The worker catches up | Points an hour late |
| Message cannot be read (*tested*) | Parked after 5 tries | Someone who reads the error log | Points missing |

**Where in the code**

- Points saved, then confirmed: `worker.py:29`, `worker.py:34`
- Adding to the balance without checking the order: `worker.py:12`
- Setting a message aside: `worker.py:24`

## 5. Data

| Data | Authority | Written by | Looked up by | Removed by |
|---|---|---|---|---|
| Balance | `balances` table | Worker | Buyer number | Nothing |
| Paid order | The shop's own database | Shop | Not from here | Not from here |

One row per buyer: `buyer_id = 7, points = 130`.

## 6. Running it

| Setting | Value | Effect |
|---|---|---|
| Tries before parking | 5, in the code | Fewer lose messages in a short outage. More delay noticing a bad one |
| Time a message stays hidden | 30 s, *assumed* | Must be longer than the slowest save, or points double |

More workers can run side by side. Watch the age of the oldest message, and count orders that have more than one `points added` line. Queue length alone does not show doubled points.

## 7. Decisions and risks

| Decision | Reason | Given up |
|---|---|---|
| Confirm after saving | A crash never loses points | A crash can double them |
| Keep only a total | One small table, one fast read (*inferred*) | No history, no safe repeat, no refunds |

| Risk | What to do |
|---|---|
| Points added twice, [explained above](#if-it-stops-or-fails) | Record each order with its points, and skip orders already recorded: [the plan](../points-history/README.md) |
| The API may show anyone's points | Find out who checks the caller before this function runs |
| Orders set aside are forgotten | Alert on the `parked` log line, and write down how to put them back |

## Taking it over

1. Run `python3 test_worker.py`. The second test shows the doubled points.
2. Read `handle_next` in `worker.py`. It is the whole flow.
3. A safe first change: log a warning when a message arrives with `tries` above 1.

## Unknown

| Question | Why it matters | Where to look |
|---|---|---|
| How long is a message hidden? | Too short doubles points without any crash | The queue's settings |
| Who checks the caller of the API? | Privacy | Whatever sits in front of `api.py` |
