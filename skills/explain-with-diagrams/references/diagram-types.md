# Diagram types

Read the sections for the types you are drawing. The skeletons use a made-up order system; replace every name and value.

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

**Choose the failure** by asking what happens if a participant stops right after each write or send. Draw the one with the worst result.

**Common mistake:** only the success path, or arrows named after functions with no hint of what they carry.

Keep to about 7 participants and 15 messages. When it runs longer, split it where the work is handed over, such as at a queue or a saved record. Use `alt` for outcomes, `loop` for retries with the limit written in, and `Note over` for waiting. Turn on `autonumber`, so the text can say "step 4". Shade the worst failure, even when its branch holds only a note.

**Keep the normal path readable from top to bottom.** When a failure ends the flow halfway, use `break`. The steps after it then continue at the same level, instead of sinking into nested `alt` boxes:

```text
A->>D: mark the alert as taken
break process stops here
    rect rgba(255, 130, 60, 0.18)
        Note over A,D: Taken but never sent.<br/>Nobody retries it
    end
end
A->>P: send the alert
```

For something a participant does alone, use `Note over A`. A message to itself puts its text on top of the line and the number.

```mermaid
sequenceDiagram
    autonumber
    participant B as Browser
    participant A as Order API
    participant P as Payment provider
    participant D as Order database
    B->>A: POST /orders {cart: 77}
    A->>P: charge 30.00, key = cart 77
    Note over A,P: Request thread blocked, 3 s limit
    alt charged
        P-->>A: paid
        A->>D: insert order 1042, PAID
        A-->>B: 201 {order: 1042}
    else no answer within 3 s
        rect rgba(255, 130, 60, 0.18)
            A->>D: insert order 1042, PAYMENT_UNKNOWN
            A-->>B: 202, still checking
            Note over A,D: A job asks the provider later, using the same key
        end
    end
```

## Data lifecycle

**Must show:** what creates the data, each place it is copied to, what changes it, and what removes it from each place. Mark which copy is the authority.

**Common mistakes:** stopping at "saved", when expiry, deletion, and leftover copies are the reason to draw this one. Or putting every kind of record in one picture, with all lines meeting at a single "delete" box.

Draw the one record that matters most. If several matter, give each its own row, read from created to removed, with its own ending. Put the rest in a table.

```mermaid
flowchart LR
    C["Checkout"] -->|create| D[("orders<br/>authority<br/>kept 7 years")]
    D -->|"copied within 5 s"| S[("search index<br/>copy")]
    D -->|"nightly export"| W[("warehouse<br/>copy, no expiry")]
    X["Account deletion"] -->|"erases buyer fields"| D
    X -->|"removes entry"| S
    X -. "not covered" .-> W
    classDef entry fill:#d6ecff,stroke:#1f2937,color:#1f2937
    classDef store fill:#fff0b8,stroke:#1f2937,color:#1f2937
    class C,X entry
    class D,S,W store
```

## Flowchart

**Must show:** one entry, the exact condition at each branch, and an end for every branch.

**Common mistake:** a chain of steps with no decisions. Use a sequence or a numbered list for that.

It should fit on one screen. Diamonds grow with their text, so for a condition longer than a few words use a plain box ending in a question mark, and lay the chart out with `LR`. When lines to a shared ending cross, repeat the ending instead.

```mermaid
flowchart TD
    F["Email send failed"] --> T{"Timeout or 5xx?"}
    T -- "no, address rejected" --> G["Mark undeliverable, stop"]
    T -- yes --> N{"Fewer than 5 tries?"}
    N -- yes --> R["Queue again after 1, 2, 4, 8 min"]
    N -- no --> P["Move to failed emails, alert"]
    classDef entry fill:#d6ecff,stroke:#1f2937,color:#1f2937
    classDef work fill:#e4dafc,stroke:#1f2937,color:#1f2937
    classDef failure fill:#ffdcc7,stroke:#1f2937,color:#1f2937
    class F entry
    class T,N,R work
    class G,P failure
```

## State machine

**Must show:** the states of one thing, the event and condition on every transition, and the final states.

**Common mistake:** drawing process steps as states. A state is something you could read from storage or memory at rest.

Check each state for a way out. A non-final state that only leaves on an event that may never come needs a time limit.

```mermaid
stateDiagram-v2
    [*] --> PAID: charge confirmed
    [*] --> PAYMENT_UNKNOWN: no answer in 3 s
    PAYMENT_UNKNOWN --> PAID: provider says charged
    PAYMENT_UNKNOWN --> CANCELLED: provider says not charged
    PAID --> SHIPPED: parcel handed over
    SHIPPED --> [*]
    CANCELLED --> [*]
```

## Concurrency swimlane

**Must show:** one lane per thread, process, event loop, or worker, with its count. Work is a solid bar and waiting is a dashed bar, also when a worker waits in the middle of its job. Show hand-offs, and what ends each wait.

**Say whether the horizontal axis is measured time or only order.** If it shows times but a bar is not to scale, such as a 5-second job beside 10-minute ones, draw it narrow with its label outside, or say "not to scale".

**Common mistake:** drawing the pools and queues and calling it done. That shows what exists, not who is stuck. If both matter, draw both.

Start from `assets/swimlane.svg`. Mermaid has no good equivalent; if you must stay in Mermaid, use a sequence diagram whose participants are the threads, with `activate` for work and `Note over` for waiting.

## Entity relationship

**Must show:** the tables involved in the question, their keys, how many of each relate, and the lookup each one serves.

**Common mistake:** every column of every table. Show keys and the columns that matter here. Put the rest in a table with example values.

For stores without joins, draw which lookups share the same data and which copy is the authority.

```mermaid
erDiagram
    ORDERS ||--|{ ORDER_LINES : contains
    ORDERS ||--o{ PAYMENT_ATTEMPTS : "paid by"
    ORDERS {
        bigint id PK
        bigint buyer_id "index: my orders"
        text status
    }
    PAYMENT_ATTEMPTS {
        text idempotency_key PK
        bigint order_id FK
        text result
    }
```

## Deployment

**Must show:** what runs where, how many, what each zone or region shares, and where traffic enters.

**Ask of each box:** if this one stops, what else stops? If the drawing does not answer that, add the shared part.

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

**Common mistake:** two unrelated drawings the reader must compare by hand. Keep every unchanged box in the same place.

If old and new will run together for a while, add that middle state. It is often where things break.
