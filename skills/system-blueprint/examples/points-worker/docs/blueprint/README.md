# Points service

> Describes `worker.py`, `api.py`, and `schema.sql` in this folder. Unmarked statements were confirmed in the code; *tested* ones were run with `python3 test_worker.py`. The queue's own settings are not in the code and are marked *assumed*.

## In one minute

Buyers earn one point for every whole euro they spend, and see their points in the app.

- **Earn.** When an order is paid, the shop puts it on a queue. A worker takes one order at a time, adds the points to the buyer's balance, and tells the queue that the order is finished.
- **Look.** The app asks a small API, which reads the balance.

![How a buyer gets points, and sees them](overview.svg)

## The flows

| Flow | What starts it | What it does | |
|---|---|---|---|
| Add points | An order is paid | Turns the amount into points and adds them | [Main](#add-points) |
| Show points | A buyer opens the app | Reads one row. No row means 0 points | Short |
| Set an order aside | An order comes back for the sixth time | Moves it out of the queue and writes one line to the log | Short, [below](#when-it-does-not-work-the-first-time) |

**Words to know.** To *confirm* an order means telling the queue that it is finished. Until then, the queue keeps it, and gives it to a worker again after a while.

## Add points

**Example:** buyer 7 has 100 points and pays 30.00 for order 1042.

![How order 1042 becomes 30 points](add-points.svg)

1. **Hand over.** The shop puts `{"order_id": 1042, "buyer_id": 7, "total_cents": 3000}` on the queue. Its part ends here.
2. **Take.** A worker takes the order. The queue hides it from the other workers for 30 seconds (*assumed*).
3. **Add.** The worker turns 3000 cents into 30 points and adds them in one transaction.

   | | Before | After |
   |---|---|---|
   | `balances`, buyer 7 | 100 | 130 |

4. **Confirm.** The worker tells the queue that order 1042 is finished, and the queue deletes it.

### Why save first and confirm afterwards

The queue is the memory of what is still to do. As long as an order is not confirmed, it cannot get lost: if the worker stops halfway, the queue gives the order to another one. The price is that an order can be handled twice, and then its points are added twice, because the balance does not remember which orders it holds (*tested*).

### When it does not work the first time

The worker does not confirm, and does nothing else. After 30 seconds the queue gives the order out again. When it comes back for the sixth time, the worker sets it aside, so that one unreadable order does not keep everybody busy (*tested*).

### Good to know

| Question | Answer |
|---|---|
| Who works | One worker process, one order at a time. More workers can run side by side |
| Who waits | The worker waits for the database. Neither the shop nor the buyer waits |
| Done when | The points are saved. The queue learns it right after |
| Orders out of order | Same total, because adding works in any order |
| Following one order | Log line `points added` with the order number |

## Data

| Where | One row or entry | Written by | Kept |
|---|---|---|---|
| `balances` table | Buyer 7 has 130 points | Worker | For good |
| Paid-orders queue | Order 1042, buyer 7, 30.00 | Shop | Until confirmed or set aside |

## Ways in, dependencies, settings

| | Name | Used for |
|---|---|---|
| Way in | Paid-orders queue | Orders from the shop |
| Way in | `get_points` | The app. Who checks the caller is *unknown*; this function does not |
| Depends on | Database | Balances |

| Setting | Value | What it changes |
|---|---|---|
| Tries before an order is set aside | 5, in the code | How long a short outage may last: about 2.5 minutes |
| Time an order stays hidden | 30 s, *assumed* | How soon it is tried again. Must be longer than the slowest save |

## Where in the code

- Taking an order, setting it aside, confirming it: `worker.py:21`
- Turning cents into points and adding them: `worker.py:9`
- Reading the balance: `api.py:4`
