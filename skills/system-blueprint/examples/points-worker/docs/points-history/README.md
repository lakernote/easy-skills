# Change: keep a history of points

> A plan, based on [the system as it is today](../blueprint/README.md). Volumes and limits marked *assumed* need an answer before work starts.

## In one minute

Support must be able to tell a buyer which order gave which points. Today only a total exists. We add a table with one row per order, let the worker fill it, move the app over to it, and then drop the old total. Because each order can be in the new table only once, this also ends the doubled points.

**Watch out:** an old worker changes the total without writing history. If one is still running after the opening rows are created, buyers lose its points when the app switches. The [hourly comparison](#what-changes-in-the-data) shows this, so the switch waits for it.

## The three stages

![Both forms are written in one transaction until every reader has moved](stages.svg)

| | Today | Together | Afterwards |
|---|---|---|---|
| Who writes | Worker: total | Worker: history and total, in one transaction | Worker: history |
| Who reads | API: total | API: total, then history once the comparison is clean | API: history |
| Which is right if they differ | The total, the only copy | The one the API reads | The history, the only copy |
| Same order twice | Counted twice | Second one skipped | Second one skipped |
| Move on when | The new table exists | Two weeks after the switch without a difference | — |
| Way back | — | Switch the API back. Before releasing the old worker again, **empty the history**, because it will have gaps | **Needs a repair first:** rebuild the total from the history |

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
| New worker handles the order | `order:1042` = 30 | 130 |
| Opening row added | `opening:7` = 100, `order:1042` = 30 | 130 |

The worker inserts the history row first. Only if that row is new does it add to the total. Both happen in one transaction, so a crash leaves neither or both.

Opening rows are added once no old worker is running, one buyer per transaction: lock their total, then add up their history in a second query, then insert the difference. Adding up before locking could miss an order that arrives in between.

From then on this comparison runs every hour, and must find nobody:

```sql
SELECT b.buyer_id FROM balances b
LEFT JOIN points_history h ON h.buyer_id = b.buyer_id
GROUP BY b.buyer_id, b.points
HAVING b.points <> COALESCE(SUM(h.points), 0);
```

## Decisions and risks

| Decision | Chosen, and why | Given up | What would change it |
|---|---|---|---|
| How the two stay equal | Write both in one transaction, because both tables are in one database | Nothing to run beside it, but the worker is briefly more complex | History in another database: then copy from the change log |
| Old points | One opening row per buyer | Buyers cannot see orders from before the change | The shop can export its old orders |
| Points already doubled (*undecided*) | Leave them in the opening row. There is no record to correct them from | Buyers keep points they did not earn | Someone can list the affected orders |
| Smaller fix for doubling only | Not chosen: a table of counted orders would be enough for that | It is a day's work with no move at all | Support no longer needs the history |

| Risk | What the user sees | What to do |
|---|---|---|
| An old worker is still running when opening rows are added | Points missing after the switch | Check the deployment tool first, and switch only after a clean comparison |
| Something else reads `balances`, such as a report (*unknown*) | It breaks when the total is dropped | Search other repositories and the database's access log before dropping it |
| Adding up a long history is slow | The app waits for the points | Measure the busiest buyer. Below 10,000 orders, an index on `buyer_id` is enough (*assumed*) |
| Old worker saves order 1042 and dies, new worker gets it again | Counted twice one last time | Accept it. The old worker left no history row to check |
