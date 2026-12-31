# Diagram types

Read the sections for the types you are drawing. The templates and skeletons explain a made-up online shop; replace every name and value.

- [Overview](#overview)
- [Inside](#inside)
- [Sequence](#sequence)
- [Pipeline](#pipeline)
- [Thread map](#thread-map)
- [Swimlane](#swimlane)
- [Tables](#tables)
- [Data lifecycle](#data-lifecycle)
- [State machine](#state-machine)
- [Decision](#decision)
- [Deployment](#deployment)
- [Comparison](#comparison)
- [Before/after](#beforeafter)

## Overview

**After looking, the reader can say** what the system is for, who uses it for what, what it does inside for each of them, and where the data ends up.

From top to bottom, starting from `assets/overview.svg`:

1. **Who starts it**, as zones with a large icon and a few words on what they want. Group them by what they do: who writes, who reads, who cleans up. Each group is a flow and has a color.
2. **The ways in**, as filled labels on the border, with their real names: `POST /orders`, a topic, "every day at 02:00". Show how something arrives when that is special, such as a topic drawn as partitions of cells.
3. **The system** as a large dark frame around everything that is ours. Inside, one panel for each flow with its three to six steps as cards. If the system has several services, each panel is a service and carries its name. Show the clever part: the 220 messages of a batch, the three checks, the lines that wait their turn.
4. **Middleware** between the parts it connects: a queue as cells, a cache with its keys. A topic that other systems write to stands above the border, between them and the way in.
5. **Storage** in the lower part of the frame, with its kind and example rows.
6. **The ways out**, as white labels on the border, and below them the outside systems, in gray. Say in each box whether we wait for its answer or only tell it something.

**A library** has no users or endpoints of its own. The program that uses it stands at the top and calls its functions, the ways in. If the library calls back, that code stands below the border in gray, and the ways out are the functions it must provide.

Give the panels widths that fit what is inside; they need not be equal. A fourth or fifth flow that matters less gets a narrow panel, or a line in the text. Leave out logs, metrics, and health checks unless the system is about them.

**Too thin when** the frame of the service contains one box with its name. **Too full when** the panels show settings and rare branches; those go into the picture of that flow.

## Inside

**The reader can say** which part of the code does what, and where to open the editor.

Start from `assets/inside.svg`. Rows are layers: what comes in, what is decided, what goes out. Boxes are classes or modules, with a plain name, the code name, and what it does. Colors are flows, so the reader sees which parts are shared. Name about 10 to 18 parts that carry the work; list helpers and settings in the text.

Below the last layer, storage is amber and outside systems are gray.

Put the parts of one flow below each other, so that its lines run straight down.

## Sequence

**The reader can say** what happens first, who waits for whom, and when the one who asked gets an answer.

Start from `assets/sequence.svg` for a main flow:

1. **Phases** are bands with a name on the left: Check, Pay, Finish. They are what the reader remembers. Three to five of them.
2. **Solid bars are work, dashed bars are waiting.** A call within the same process is work, not waiting. Give the waits their time limit.
3. **Messages say what they carry**: "8 left, 30.00". Dashed lines are answers.
4. **What happens inside one participant** gets a small card or a grid of cells on its line, for example the 8 rows that are written.
5. **When the answer goes out** is easy to see, and so is what continues after it.

Draw the head of each participant as its kind: a queue with a dark border, storage in amber, an outside system in gray, our own parts in the color of the flow.

Use 4 to 6 participants and up to about 12 messages. When it runs longer, split it where work is handed over, such as at a queue.

For a side flow, use Mermaid:

```mermaid
sequenceDiagram
    autonumber
    box rgba(100, 116, 139, 0.10) People
        participant B as Buyer
    end
    box rgba(37, 99, 235, 0.10) The shop
        participant A as Order API
        participant D as Orders table
        participant W as Email worker
    end
    box rgba(100, 116, 139, 0.10) Outside
        participant P as Card provider
    end
    B->>A: pay for cart 77
    A->>D: product 12?
    D-->>A: 8 left, 30.00
    A->>P: charge 30.00
    Note over A,P: waits 3 s at most
    P-->>A: paid
    A->>D: save order 1042, PAID
    A-->>B: “thank you”, 1042
    A-)W: receipt for 1042
    Note over W: later, from a queue
```

`-)` is a message nobody waits for. Use `alt` when the way splits, `loop` for repeats with the limit in words. A `box` title must not contain brackets, or its color is lost. For something a participant does alone, use `Note over A`; a message to itself puts its text on top of the line.

## Pipeline

**The reader can say** what each stage does to the data, and how much is left after it.

Start from `assets/pipeline.svg`. Stages run from left to right, three to six of them. Draw the amount as the height of the shape, and give each stage a number of items, what it does in a few words, and what it takes. When the shape of the data changes instead of its amount, draw one small example of it between the stages: the sentence, the words, the numbers.

For time, use one bar divided to scale. It shows at once which stage takes longest.

## Thread map

**The reader can say** who does the work in each flow, how many of them there are, and whether the one who asked waits.

Start from `assets/thread-map.svg`. Most systems have only a few patterns, so draw the patterns, not every pool:

- **Do it yourself**: one thread does everything.
- **Split it and wait**: one thread hands out parts and waits for the results.
- **Hand it over and go on**: one thread leaves a note in a queue; another picks it up.
- **Start a helper and watch it**: a process starts another for one job, waits, and survives if it crashes. Draw the processes as frames with their threads inside.

Name the flows that use each pattern. Below, a table lists each pool with its size, its queue, and what happens when the queue is full. Without pools, list each thread or process instead: how many, what it waits for, and how long it lives. Read those from the code and the production settings: a pool can have a queue without a limit, or let the caller do the work.

To show *when* they work, add a swimlane.

## Swimlane

**The reader can say** who works at the same time, who waits, and what ends the wait.

Start from `assets/swimlane.svg`:

1. **Lanes** are threads, processes, or people, with their count. The queue they take work from is the lane on top.
2. **Solid bars are work, dashed bars are waiting or free.** Leave no gap unexplained.
3. **Color by what belongs together**, such as one buyer. The reader then sees by himself that A1, A2, and A3 run after each other while B1 runs beside them.
4. **Number the hand-overs**: taken, handed out, all done, confirmed.

Say whether the horizontal axis is measured time or only order. If the user asks for everything in one file, use a Mermaid sequence whose participants are the threads.

## Tables

**The reader can say** which rows one action writes, and which table answers which question.

Start from `assets/tables.svg`:

1. **Left: the action.** Middle: the tables it writes, each with two or three real-looking rows. Right: the questions people ask, each pointing at the table that answers it.
2. **Mark the same value with the same color** in every table. It shows how the rows belong together without a single line between them.
3. **Say what one row stands for** in the head of each table.
4. **Say why a copy exists**: "sorted by buyer".

Show the keys and the columns that matter here; list the rest in the text. For more than about six tables, or when only the relations matter, use Mermaid:

```mermaid
erDiagram
    ORDERS ||--|{ ORDER_LINES : contains
    ORDERS ||--|{ PAYMENT_ATTEMPTS : "paid by"
    ORDERS {
        bigint id PK
        bigint buyer_id "index: my orders"
        text status
    }
    ORDER_LINES {
        bigint order_id FK
        int line
        text product
    }
    PAYMENT_ATTEMPTS {
        bigint order_id FK
        int try
        text result
    }
```

## Data lifecycle

**The reader can say** where the record comes from, where it is kept at each point in its life, and what finally removes it.

Start from `assets/lifecycle.svg`. The top line is its life in four to six moments with an icon, a word, a date, and what makes it happen. Below, one bar for each place that keeps it, starting when the copy is made and ending when it is gone. Say in the bar how fast or how long. Give the order of deletion if there is one, and who does it.

Follow one record. When one message leaves traces in a dozen places, draw those that hold the message itself, and list the others.

## State machine

**The reader can say** what a normal life looks like and which side ways exist.

Start from `assets/state.svg`. The normal life runs along the top with thick lines. Side ways go down, thin and gray. Lines say what makes it move: "paid", "30 minutes, no payment". Below each name, say what is true in that state. End states are filled.

A state is something you could read from storage while nothing moves. Steps of a process are a sequence.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> NEW
    NEW --> PAID: paid
    PAID --> SENT: packed
    SENT --> DONE: arrived
    NEW --> EXPIRED: 30 minutes, no payment
    PAID --> CANCELED: buyer cancels
    classDef work fill:#eaf2ff,stroke:#2563eb,color:#1f2937
    classDef done fill:#c6ecd3,stroke:#15803d,color:#1f2937
    classDef side fill:#dbe3ec,stroke:#64748b,color:#1f2937
    class NEW,PAID,SENT work
    class DONE done
    class EXPIRED,CANCELED side
```

## Decision

**The reader can say** where a given case ends up, and which way most of them go.

Start from `assets/decision.svg`. Questions run down the middle in the order the code asks them, worded as a person would ask. Below each, a few words on how it is known. One answer always leads down, the other to the side, and each ending shows the place it leads to with its icon. Say how often each way is taken, or how long it takes, if you know it.

Past about five questions, merge the ones that end the same way, or use a table of cases.

```mermaid
flowchart TD
    S(["Show me order 1042"]) ==> A("Seen in the last 5 minutes?")
    A -->|yes| M["Memory, 0.1 ms"]
    A ==>|no| B("Younger than 3 months?")
    B ==>|yes| T[("orders table, 5 ms")]
    B -->|no| R[("Archive, 2 s")]
    classDef ask fill:#ffffff,stroke:#2563eb,color:#1f2937
    classDef fast fill:#e9f8ef,stroke:#15803d,color:#1f2937
    classDef store fill:#fff8e8,stroke:#b7791f,color:#1f2937
    class S,A,B ask
    class M fast
    class T,R store
```

## Deployment

**The reader can say** what runs where, how many copies, and which way a request takes through it.

Start from `assets/deployment.svg`. Frames are places: regions, data centers, machines. Inside, draw each copy as its own small box, so that three servers look like three. Follow one request with numbers, and show how data gets from one place to the other. Two places with the same content stand side by side with the same layout; differences are then easy to see.

If it only repeats the overview with places around it, leave it out and write one sentence.

## Comparison

**The reader can say** how the two approaches work, and when to use which.

Start from `assets/compare.svg`. Both sides solve the same example in the same drawing style, so that the difference is in the picture: many colored cells on one side, one on the other. Below, a table asks both the same three to five questions. Be fair: each side has something it is good for.

This is also the type for "why not simply…", which newcomers always ask.

## Before/after

**The reader can say** what is new, what stays, and what it brings.

Start from `assets/before-after.svg`. Same layout on both sides. Before is gray, after is colored, and only new parts have the new color and the word *new*. The table below gives what is measured or estimated on both sides, and what has to be run in addition.

If old and new run together for a while, add that as a third picture between them.
