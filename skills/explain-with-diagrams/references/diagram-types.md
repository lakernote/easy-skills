# Diagram types

Read the sections for the types you are drawing. The templates and skeletons use a made-up order system; replace every name and value.

What makes each of these easy to follow is a fixed place for every kind of thing: rows and columns that mean something, one numbered example, and the worst failure marked where it happens. Copy the template's structure, then change the number of rows and columns to fit. The Mermaid versions are for a single file, or for a project that keeps its diagrams in Mermaid.

- [Overview](#overview)
- [Sequence](#sequence)
- [Data lifecycle](#data-lifecycle)
- [Flowchart](#flowchart)
- [State machine](#state-machine)
- [Concurrency swimlane](#concurrency-swimlane)
- [Entity relationship](#entity-relationship)
- [Deployment](#deployment)
- [Before/after](#beforeafter)

## Overview

**Must show:** the system boundary, who calls in, what it depends on, where state is kept, and one real request numbered from start to end.

**Boxes are** people, things that run, and things that store data. Do not mix in classes, teams, or features.

**Lay it out as a grid before drawing anything.** The grid is what makes the picture easy to follow:

1. **Rows are channels**, two to four of them: the different ways work comes in. Name each by who starts it, and add the one thing that sets it apart, such as *read only*, *after approval*, or *later*.
2. **Columns are places**, from left to right: people, the channel or front door, our program, what it runs or stores, external systems. A dashed frame marks what we own.
3. **Put each box in a cell.** The same kind of thing goes in the same column in every row.
4. **Make a box that several rows pass through tall**, so it spans them. This is usually the main program or a shared store. Every line to it is then short and straight.
5. **Number one example through the rows**, five to ten steps. It should cross from one row to the next. When something waits for a person, the numbers go to that person and come back. The last number brings the result to whoever asked, in the row where the example began.

```text
              people    | channel      | our program | runs or stores | external
asked         colleague | chat         |             | helper (reads) | logs
approved      owner     | private room | (same box)  | helper (acts)  | ticket system
called        colleague | phone        | web page    | voice helper   | voice model
```

**Common mistakes:**

- *Squeezed.* Merging the people, rooms, or tools that differ into one box, or pushing the approval into a corner, to have fewer boxes. Ten to fifteen boxes in a clear grid read faster than six with everything folded in.
- *Tangled.* Lines that bend around boxes. Move the boxes, or make one tall, until nearly every line is straight.
- *Everything joined to everything.* Leave out links that belong to no row.
- *Boxes full of text.* A name and at most two short lines, also in each part of a tall box. What a box does in detail belongs in the document.

**Draw it as an SVG.** Copy `assets/overview.svg` beside the document. Keep its row labels, column heads, icons, and number style, and replace the rest. It also shows a title that makes a point, a line naming the example, the worst failure where it happens, and two or three lines below that say what follows from it. If a common case takes a shorter path than the example, say so there.

**When the user wants a single file**, use Mermaid and keep the same emphasis: `==>` for the numbered path, `-->` for side links, and an orange branch for the worst failure. `linkStyle` counts links from 0 in the order they are written, so check that it colors the right one. Keep at most 5 boxes in a row from left to right: a longer row shrinks until nobody can read it. Leave out replies and links that run backward.

```mermaid
flowchart LR
    B["Browser"] ==>|"1 checkout"| A
    subgraph ours["Order system"]
        A["Order API"] ==>|"3 save order"| D[("Order database")]
        A ==>|"4 enqueue email"| Q[("Email queue")]
        A -.->|"stops after 2"| X["Card charged,<br/>no order"]
        Q ==>|"5 take job"| W["Email worker"]
    end
    A ==>|"2 charge card, 3 s limit"| P["Payment provider"]
    W ==>|"6 send"| E["Email provider"]
    H["Support staff"] -->|"look up order"| A
    classDef entry fill:#d6ecff,stroke:#1f2937,color:#1f2937
    classDef work fill:#e4dafc,stroke:#1f2937,color:#1f2937
    classDef store fill:#fff0b8,stroke:#1f2937,color:#1f2937
    classDef outside fill:#d5f2df,stroke:#1f2937,color:#1f2937
    classDef failure fill:#ffdcc7,stroke:#b03a06,stroke-width:2px,color:#1f2937
    classDef zone fill:#f6f8fb,stroke:#9aa5b4,color:#1f2937
    class B,H entry
    class A,W work
    class D,Q store
    class P,E outside
    class X failure
    class ours zone
    linkStyle 3 stroke:#b03a06,stroke-width:3px
```

## Sequence

**Must show:** what starts it, each message with its content, when data is written, when the caller gets its answer, and at least one failure that matters.

**Give it structure:**

1. **Group the participants** with `box`: people, ours, external. Order them so that most messages go to a neighbor.
2. **Number the messages** with `autonumber`, so the text can say "step 4".
3. **Say who waits, and for how long**, in a note on the one who waits.
4. **Shade the worst failure**, even when its branch holds only a note. Find it by asking what happens if a participant stops right after each write or send.

**Common mistake:** only the success path, or arrows named after functions with no hint of what they carry.

Use Mermaid; no template needed. Keep to about 7 participants and 15 messages. When it runs longer, split it where the work is handed over, such as at a queue or a saved record. Use `alt` for outcomes and `loop` for retries with the limit written in.

```mermaid
sequenceDiagram
    autonumber
    box rgba(100, 160, 230, 0.12) People
        participant B as Buyer
    end
    box rgba(140, 110, 220, 0.08) Ours: order system
        participant A as Order API
        participant D as Orders database
    end
    box rgba(90, 180, 120, 0.12) External
        participant P as Card provider
    end
    B->>A: pay for cart 77
    Note over B: waits,<br/>up to 3 s
    A->>P: charge 30.00, key = cart 77
    alt charged
        P-->>A: paid
        A->>D: insert order 1042, PAID
        A-->>B: “paid”, order 1042
    else no answer within 3 s
        rect rgba(255, 120, 40, 0.3)
            A->>D: insert order 1042, PAYMENT_UNKNOWN
            A-->>B: “still checking”
            Note over A,D: Maybe charged. Stays unknown<br/>if the provider never answers
        end
    end
```

A `box` title must not contain brackets, or its color is lost.

**Keep the normal path readable from top to bottom.** When a failure ends the flow halfway, use `break`. The steps after it then continue at the same level, instead of sinking into nested `alt` boxes:

```text
A->>D: mark the alert as taken
break process stops here
    rect rgba(255, 120, 40, 0.3)
        Note over A,D: Taken but never sent.<br/>Nobody retries it
    end
end
A->>P: send the alert
```

For something a participant does alone, use `Note over A`. A message to itself puts its text on top of the line and the number.

## Data lifecycle

**Must show:** what creates the data, each place it is copied to, what changes it, and what removes it from each place. Mark which copy is the authority.

**Lay it out as bars over time.** Start from `assets/lifecycle.svg`:

1. **Rows are places** that keep the data. Put the authority between its copies, so that no copy line crosses a bar. With more than two copies, write "copied from orders" in the bar instead of drawing the line.
2. **Columns are moments**, numbered in order: created, copied, changed, removed. They need not be to scale.
3. **A bar is one stored copy.** It starts when the copy is made, holds the example values, and ends when it is removed. Start a new bar where the values change. **Bars end in the order the copies go**, even when the rules are as unlike as "last 500", "7 days", and "on restart". Write each rule at the end of its bar.
4. **A bar that never ends** runs to the edge with an arrow. Data that outlives its purpose is usually the worst failure here, so make that part orange.

**Common mistakes:** stopping at "saved", when expiry, deletion, and leftover copies are the reason to draw this one. Or putting every kind of record in one picture. When one message leaves traces in a dozen places, draw the three to five that hold the message itself, and put the rest in a table. Or bars that all stop at the same place, with the real answer in a column of text: then nobody sees which copy lives longest.

```mermaid
flowchart LR
    C["Order paid"] ==>|"1 save"| D[("Orders<br/>authority, 7 years")]
    D ==>|"2 copy, 5 s later"| S[("Search<br/>copy")]
    D ==>|"3 export, that night"| W[("Warehouse<br/>copy, no end date")]
    S -->|"4 account deleted"| SX["Entry removed"]
    W -->|"4 account deleted"| WX["Ada’s name stays"]
    classDef entry fill:#d6ecff,stroke:#1f2937,color:#1f2937
    classDef store fill:#fff0b8,stroke:#1f2937,color:#1f2937
    classDef work fill:#e4dafc,stroke:#1f2937,color:#1f2937
    classDef failure fill:#ffdcc7,stroke:#b03a06,stroke-width:2px,color:#1f2937
    class C entry
    class D,S,W store
    class SX work
    class WX failure
```

## Flowchart

**Must show:** one entry, the exact condition at each branch, and an end for every branch.

**Lay it out as a list of checks.** Start from `assets/decision.svg`:

1. **Checks run down the left**, numbered in the order the code makes them. Word each so that the same answer always leads down.
2. **The other answer goes right**, straight to where it ends. Endings line up in one column.
3. **A last column answers what the reader asks next** about each ending, such as who finds out or what the user sees. An empty answer there is often the worst failure.
4. **One example runs down in dark lines.** The other branches are gray.

**Common mistake:** a chain of steps with no decisions. Use a sequence or a numbered list for that. Or a second chart or table added below the first. Past about 6 checks, merge those that end the same way, or give the part that splits further a picture of its own. A tree that really splits into equal halves can stay a tree.

In Mermaid use plain boxes with a question mark, because diamonds grow with their text. Repeat an ending when lines to it would cross.

```mermaid
flowchart TD
    F(["Email failed, 2nd time"]) ==> T("1. A temporary error?")
    T ==>|yes| N("2. Fewer than 5 tries?")
    N ==>|yes| R["Send again after 2 min"]
    T -->|no| G["Mark address as bad"]
    N -->|no| P["Failed emails: no alert"]
    classDef entry fill:#d6ecff,stroke:#1f2937,color:#1f2937
    classDef work fill:#e4dafc,stroke:#1f2937,color:#1f2937
    classDef failure fill:#ffdcc7,stroke:#b03a06,stroke-width:2px,color:#1f2937
    class F,T,N entry
    class R,G work
    class P failure
```

## State machine

**Must show:** the states of one thing, the event and condition on every transition, and the final states.

**Lay it out by how well things are going.** Start from `assets/state.svg`:

1. **Rows are conditions**: on track, in doubt, ended. The normal life runs straight along the top row.
2. **Columns follow time.** Put a state in doubt below the state it hopes to reach, so its line back up is straight.
3. **Under each name, write what someone notices** in that state, such as what the user sees.
4. **Final states have a double edge.** Number one example, preferably one that leaves the top row and comes back.

Check each state for a way out. A non-final state that only leaves on an event that may never come needs a time limit. If it has none, that is the failure to mark.

**Common mistake:** drawing process steps as states. A state is something you could read from storage or memory at rest.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> PAID: charged
    [*] --> PAYMENT_UNKNOWN: no answer in 3 s
    PAYMENT_UNKNOWN --> PAID: provider says charged
    PAYMENT_UNKNOWN --> CANCELLED: provider says not charged
    PAID --> SHIPPED: parcel handed over
    SHIPPED --> [*]
    CANCELLED --> [*]
    classDef work fill:#e4dafc,stroke:#1f2937,color:#1f2937
    classDef done fill:#d5f2df,stroke:#1f2937,color:#1f2937
    classDef stuck fill:#ffdcc7,stroke:#b03a06,stroke-width:2px,color:#1f2937
    class PAID work
    class SHIPPED,CANCELLED done
    class PAYMENT_UNKNOWN stuck
```

## Concurrency swimlane

**Must show:** who works, who waits, for whom, and what ends each wait.

**Lay it out as lanes over time.** Start from `assets/swimlane.svg`:

1. **Rows are threads, processes, event loops, or workers**, each with its count. Add a row on top for the work that piles up behind them.
2. **A solid bar is work, a dashed bar is waiting**, also when a worker waits in the middle of its job. Leave no gap unexplained: an idle worker gets a dashed bar too.
3. **The wait that everybody else waits for is orange**, with its time limit, or the words "no time limit".
4. **Number the hand-offs**: work taken, handed out, finished, confirmed.

**Say whether the horizontal axis is measured time or only order.** If it shows times but a bar is not to scale, such as a 5-second job beside 10-minute ones, draw it narrow with its label outside, or say "not to scale".

**Common mistake:** drawing the pools and queues and calling it done. That shows what exists, not who is stuck. If both matter, draw both.

Mermaid has no good equivalent. If you must stay in Mermaid, use a sequence diagram whose participants are the threads, with `activate` for work and `Note over` for waiting.

## Entity relationship

**Must show:** the tables involved in the question, their keys, how many of each relate, and the lookup each one serves.

**For up to about 5 tables, show real rows.** Start from `assets/tables.svg`:

1. **One card per table**, with its name and what one row stands for. The table the others depend on goes on the left.
2. **One example in every card.** The shared key has the same value and the same color everywhere, and comes first in its card.
3. **Lines run between the cards** and say how many rows match.
4. **Mark a value that is stored twice** in orange, and say below which copy is right.

**Common mistake:** every column of every table. Show keys and the columns that matter here, and list the rest in the text.

For more tables, or a single file, use Mermaid. For stores without joins, draw which lookups share the same data and which copy is the authority.

```mermaid
erDiagram
    ORDERS ||--|{ ORDER_LINES : contains
    ORDERS ||--|{ PAYMENT_ATTEMPTS : "paid by"
    ORDERS {
        bigint id PK
        bigint buyer_id "index: my orders"
        text status "copy of the last result"
    }
    ORDER_LINES {
        bigint order_id FK
        int line
        text product
    }
    PAYMENT_ATTEMPTS {
        bigint order_id FK
        int try
        text result "authority"
    }
```

## Deployment

**Must show:** what runs where, how many, what each zone or region shares, and where traffic enters.

**Lay it out as layers across zones.** Start from `assets/deployment.svg`:

1. **Columns are what fails together**: zones, regions, or machines, each in a dashed frame.
2. **Rows are layers**, from the outside in: traffic, app, data. Something that spans the zones is one wide box across them.
3. **The last column says what happens if that layer stops.** This is the answer the reader came for.
4. **Number one request**, preferably one that has to cross from one zone to another. Mark the part whose loss stops everything.

**Common mistake:** repeating the overview with cloud icons.

```mermaid
flowchart LR
    L["Load balancer"] --> A1 & B1
    subgraph za["Zone A"]
        A1["Order API x2"]
        DP[("Database primary")]
    end
    subgraph zb["Zone B"]
        B1["Order API x1"]
        DS[("Database standby")]
    end
    A1 --> DP
    B1 --> DP
    DP -. "replication, up to 2 s behind" .-> DS
    classDef entry fill:#d6ecff,stroke:#1f2937,color:#1f2937
    classDef work fill:#e4dafc,stroke:#1f2937,color:#1f2937
    classDef store fill:#fff0b8,stroke:#1f2937,color:#1f2937
    classDef zone fill:#f6f8fb,stroke:#9aa5b4,color:#1f2937
    class L entry
    class A1,B1 work
    class DP,DS store
    class za,zb zone
```

## Before/after

**Must show:** the same layout twice, with only the changed parts highlighted, and what each change improves or costs.

**Lay it out as one row for each version.** Start from `assets/before-after.svg`:

1. **Keep every part in the same column** in all rows. A part that is added gets a column of its own, left empty in the row before.
2. **Unchanged boxes are white.** Only what changes has color, and new parts carry a *new* tag. The line or box that goes away is orange in the first row.
3. **The last column is the result**, one large number or a few words for each row, measured or marked as an estimate.
4. **Say what gets worse**, and mark where. A change with no cost has not been looked at closely.

If old and new will run together for a while, add that middle state as a row of its own. It is often where things break.

**Common mistake:** two unrelated drawings the reader must compare by hand.
