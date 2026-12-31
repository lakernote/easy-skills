# Change: keep a history of points

> A plan, based on [the system as it is today](../blueprint/README.md). Volumes and limits marked *assumed* need an answer before step 1.

## In one minute

Support must be able to tell a buyer which order gave which points. Today only a total exists. We add a table with one row per order, let the worker fill it, move the app over to it, and then drop the old total. Because each order can be in the new table only once, this also ends the doubled points.

**Watch out:** an old worker changes the total without writing history. If one is still running after the opening rows are created (step 3), its points are missing from the history, and buyers would lose them at step 4. An hourly comparison shows this, so step 4 waits for it.

## The three stages

![Both forms are written in one transaction until every reader has moved](stages.svg)

| | Today | Together | Afterwards |
|---|---|---|---|
| Who writes | Worker: total | Worker: history and total, in one transaction | Worker: history |
| Who reads | API: total | API: total, then history from step 4 | API: history |
| Which is right if they differ | The total, the only copy | The total until step 4, then the history | The history, the only copy |
| Same order twice | Counted twice | Second one skipped | Second one skipped |

## What changes in the data

```sql
CREATE TABLE points_history (
    entry_id TEXT PRIMARY KEY,   -- 'order:1042', or 'opening:7' for the points buyer 7 had before
    buyer_id INTEGER NOT NULL,
    points   INTEGER NOT NULL
);
```

Following order 1042, for buyer 7 who had 100 points:

| | `points_history` | `balances` |
|---|---|---|
| Before | nothing | 100 |
| After the order, step 2 | `order:1042` = 30 | 130 |
| After the opening row, step 3 | `opening:7` = 100, `order:1042` = 30 | 130 |

The worker inserts the history row first. Only if that row is new does it add to the total. Both happen in one transaction, so a crash leaves neither or both.

## Order of work

| Step | Do | Go on when | Stop when | Way back |
|---|---|---|---|---|
| 1 | Create the empty table | It exists | — | Drop it |
| 2 | Release the worker that writes both | No old worker is running, checked in the deployment tool | Errors in the worker log go up | Release the old worker, then **empty the history**, because it now has gaps |
| 3 | Add one opening row per buyer: total minus their history so far | The comparison below finds nobody | It finds anyone | Delete the opening rows |
| 4 | Let the API read the history | Two weeks without a difference | A difference, or reads slower than 50 ms (*assumed*) | Switch the API back. The total is still being written, so nothing is lost |
| 5 | Stop writing the total, then drop the table | — | — | **Needs a repair first:** rebuild the total from the history |

Step 3 handles one buyer per transaction: lock their total, then add up their history in a second query, then insert. Adding up before locking could miss an order that arrives in between.

The comparison, run every hour from step 3 to step 5:

```sql
SELECT b.buyer_id FROM balances b
LEFT JOIN points_history h ON h.buyer_id = b.buyer_id
GROUP BY b.buyer_id, b.points
HAVING b.points <> COALESCE(SUM(h.points), 0);
```

## Old and new at the same time

| Situation | What happens |
|---|---|
| Old worker handles an order during step 2 | Only the total changes. The opening row in step 3 includes it |
| Old worker saves order 1042 and dies, new worker gets it again | Counted twice one last time, because the old worker left no history row |
| API still reads the total during steps 2 and 3 | Correct, because the total is still written |
| Old API is still running at step 5 | It fails when the table is gone. Check that none is left before dropping it |

## Decisions

| Decision | Chosen, and why | Given up | What would change it |
|---|---|---|---|
| How the two stay equal | Write both in one transaction, because both tables are in one database | Nothing to run beside it, but the worker is briefly more complex | History in another database: then copy from the change log |
| Old points | One opening row per buyer | Buyers cannot see orders from before the change | The shop can export its old orders |
| Smaller fix for doubling only | Not chosen: a table of counted orders would be enough for that | It is a day's work with no move at all | Support no longer needs the history |

## Open questions

| Question | Why it matters | Recommended answer |
|---|---|---|
| Does anyone else read `balances`, such as reports? | They break at step 5 | Search other repositories and the database's access log before step 1 |
| How many orders does the busiest buyer have? | Adding up the history gets slower | Measure it. Below 10,000, an index on `buyer_id` is enough (*assumed*) |
| Should points already doubled be corrected? | They become part of the opening row | Leave them. There is no record to correct them from |
