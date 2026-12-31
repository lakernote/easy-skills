# Change: keep a history of points

> A plan, based on [the system as it is today](../blueprint/README.md). Volumes and limits marked *assumed* need an answer before work starts.

## In one minute

Support must be able to tell a buyer which order gave which points. Today only a total exists. We add a table with one row per order, let the worker fill it, move the app over to it, and then drop the old total. Because each order can be in the new table only once, this also ends the doubled points.

## The three stages

![From one total to a history of points](images/stages.svg)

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

From then on this comparison runs every hour. It finds buyers whose order was handled by a forgotten old worker, which writes only the total. The app switches over only when it finds nobody:

```sql
SELECT b.buyer_id FROM balances b
LEFT JOIN points_history h ON h.buyer_id = b.buyer_id
GROUP BY b.buyer_id, b.points
HAVING b.points <> COALESCE(SUM(h.points), 0);
```

## Decisions

| Decision | Chosen, and why | Given up | What would change it |
|---|---|---|---|
| How the two stay equal | Write both in one transaction, because both tables are in one database | Copying from the change log. The worker would stay as it is | History in another database: then copy from the change log |
| Old points | One opening row per buyer | Rebuilding every old order. Buyers would see them all, but only the shop has them | The shop can export its old orders |
| Points already doubled (*undecided*) | Leave them in the opening row. There is no record to correct them from | Correcting them by hand. The totals would be right | Someone can list the affected orders |
| Size of the change | The full history, because support needs to see each order | Only a table of counted orders. It ends the doubling in a day, with no move | Support no longer needs the history |

## Check before each step

| Case | What the user would see | What to do |
|---|---|---|
| An old worker is still running when opening rows are added | Points missing after the switch | Check the deployment tool first, and switch only after a clean comparison |
| Something else reads `balances`, such as a report (*unknown*) | It breaks when the total is dropped | Search other repositories and the database's access log before dropping it |
| Adding up a long history is slow | The app waits for the points | Measure the busiest buyer. Below 10,000 orders, an index on `buyer_id` is enough (*assumed*) |
| Old worker saves order 1042 and dies, new worker gets it again | Counted twice one last time | Accept it. The old worker left no history row to check |
