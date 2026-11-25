# GATE CS — Weightage and PYQ Analysis (2000–2026)

**Purpose:** decide *what to study* by expected marks per hour, not by syllabus order.
**Read with:** `GATE-2027-OFFICIAL-PATTERN.md` (pattern), `PREP-PLAN-BUCKETS-TO-JAN-2027.md` (schedule).

---

## 0. Read this first — what is Confirmed and what is Inferred

| Claim | Status |
|---|---|
| 65 Q · 100 marks · 3 h · GA 15 / Maths 13 / CS 72 | **Confirmed** (official GATE 2027 site) |
| Syllabus revised for 2027 | **Confirmed** |
| NAT/MSQ carry **no negative marking**; MCQ does | **Confirmed** |
| Subject-level marks below | **Inferred** — the stable 5-year shape of the paper, not a per-question audit |
| Per-topic frequency (which subtopic inside a subject) | **Not produced here** — see §1 |

**I did not fabricate a 2000–2026 question-by-question database.** Doing that from memory would produce confident-looking numbers that are wrong, and you would plan against fiction. §1 is how to get the real numbers in about 90 minutes, from a source you are already paying for.

---

## 1. You already own the real analysis — use it instead of a downloaded PDF pile

| Asset | Where | What it gives |
|---|---|---|
| **3,400+ GATE PYQs, 1987–2026, topic-mapped** | KG course (the one you are buying) | Exact count of questions per subtopic |
| **"Syllabus Hotspots"** | Same course | Frequency ranking built from ~40 years of papers — this *is* the weightage analysis |
| **26 previous-year papers** | Same course → "Previous Year Papers" | The full papers, timed |
| **Free cross-check** | gateoverflow.in | Community-tagged PYQs by topic |

**Do this once, and the plan below becomes exact:**

1. Open Syllabus Hotspots. For each subject, note **PYQ count** and **last-5-year count**.
2. Write those two numbers into the table in §3.
3. Any subject where the last-5-year share is **higher** than the 25-year share is a rising topic — prioritise it.
4. Re-rank the buckets in §3 by `marks × (5-year share)`.

**Rule:** if a downloaded paper pile and the course disagree, trust the course's 1987–2026 mapped dataset. Aggregator PDFs are frequently mislabelled or missing NAT questions.

---

## 2. The structural facts that decide the plan

| Fact | Consequence |
|---|---|
| GA is **15 marks for 10 questions** = 1.5 marks/question, the highest marks-per-question in the paper | GA is the single best ROI block in GATE |
| Engineering Maths is **13 marks** and almost entirely numerical | Cheap marks; do not skip Discrete Maths |
| NAT questions have **no negative marking** | Never leave a NAT blank — guess anything numeric |
| MSQ has no negative and no partial | Attempt every MSQ; a half-right guess costs nothing |
| MCQ carries −1/3 and −2/3 | Skipping a blind MCQ beats guessing |
| TOC + Compiler ≈ **13 marks** but are the most theory-heavy | Last priority, not first |
| Digital Logic + COA ≈ **13 marks**, mostly plug-and-chug | High ROI despite feeling "hard" |

---

## 3. Subject table (Inferred ranges — replace with your Hotspots numbers)

| Subject | Typical marks /100 | Range | Dominant question style | Bucket |
|---|---|---|---|---|
| **General Aptitude** | **15** | fixed | Quant + reasoning, all numerical | **1** |
| **Algorithms** | 9 | 6–12 | Recurrence, complexity, trace | **1** |
| **Operating Systems** | 10 | 8–12 | Scheduling, paging, deadlock numericals | **1** |
| **Computer Networks** | 9 | 7–11 | Subnetting, CRC, window, IP | **1** |
| **DBMS** | 8 | 6–10 | SQL, normalisation, indexing, schedules | **1** |
| **Data Structures** | 7 | 5–9 | Traversals, heaps, hashing, BST | **1** |
| **Digital Logic** | 6 | 4–8 | K-map, counters, number systems | **1** |
| **COA** | 7 | 5–8 | Cache/AMAT, pipelining, CPI | **1** |
| **Engineering Maths** | 13 | 10–15 | Discrete, linear algebra, probability | **2** |
| **C Programming** | 5 | 3–6 | Pointer/recursion trace | **2** |
| **Theory of Computation** | 8 | 6–10 | DFA/NFA/regex construction, proofs | **3** |
| **Compiler Design** | 5 | 3–7 | Parsing tables, FIRST/FOLLOW | **3** |

*(Ranges overlap and sum slightly over 100 because subjects trade marks year to year.)*

---

## 4. The five buckets

### Bucket 1 — Numerical, practice-only (no new theory needed) — **~70 marks**
> You already know the rule; you lose marks to slowness and slips. These are won by reps.

| Topic | Drill that fixes it | Target |
|---|---|---|
| CPU scheduling (FCFS/SJF/RR/priority) | 10 Gantt charts, timed | 90 s each |
| Page replacement (FIFO/LRU/Optimal) + page faults | 10 traces | 2 min each |
| Disk scheduling (FCFS/SSTF/SCAN/CSCAN) | 8 traces | 90 s |
| Banker's algorithm / deadlock detection | 5 tables | 3 min |
| Subnetting / CIDR / VLSM | 15 designs | 2 min |
| CRC, checksum, sliding window | 10 | 2 min |
| SQL queries + relational algebra | 20 queries | 2 min |
| Normalisation: highest normal form | 15 relations | 90 s |
| B+ tree order / index calculation | 8 | 2 min |
| Serialisability / conflict equivalence | 10 schedules | 2 min |
| Recurrence → complexity (Master theorem) | 20 | 60 s |
| Sorting trace + stability | 12 | 90 s |
| MST/Prim/Kruskal/Dijkstra trace | 10 | 3 min |
| Tree traversal / BST delete / heap ops / AVL | 20 | 90 s |
| Hashing: collisions, probes, load factor | 12 | 2 min |
| Cache AMAT, pipelining speedup, CPI | 15 | 2 min |
| K-map minimisation, counter design | 15 | 2 min |
| **Aptitude: all quant/DI/reasoning** | 20 Q daily | 45–60 s |

### Bucket 2 — High weightage, low effort — **~33 marks**
> Small concept, immediate marks. Learn once, drill twice.

| Topic | Why it's cheap | Effort |
|---|---|---|
| **General Aptitude** (15) | Pure technique; no memorisation | 15 min/day |
| **Engineering Maths** (13) | Formula-driven; Discrete is rule-based | 3 sessions/subject |
| **C Programming** traces (5) | Pointer/recursion rules repeat every year | 2 sessions |
| OS definitions (process/thread/IPC/file systems) | One-page recall | 1 session |
| CN layer functions + one protocol per layer | One-page table | 1 session |
| DBMS keys, integrity, ER→table mapping | Rule-based | 2 sessions |

### Bucket 3 — High weightage, high effort — **~25 marks**
> Real study. Do these **after** Buckets 1–2 are stable, never before.

| Topic | Why it's expensive | Minimum viable depth |
|---|---|---|
| TOC: DFA/NFA/regex equivalence, pumping lemma | Construction + proof intuition | Solve, don't prove |
| Compiler: LL(1)/LR parsing tables, FIRST/FOLLOW | Mechanical but long | One worked example each |
| Discrete Maths: graph theory, group theory, logic | Abstract, many exceptions | Standard PYQ types only |
| Algorithms: DP formulation, greedy correctness | Insight-dependent | 10 classic patterns |

### Bucket 4 — Low weightage, low effort — **~8 marks**
> Free marks at the end. Never study these first, never skip them.

| Topic | Time |
|---|---|
| IEEE 754 / number representation | 30 min |
| File systems, inode, FAT | 30 min |
| Basic DDL, views, triggers | 30 min |
| Number systems, complements | 30 min |
| OSI vs TCP/IP reference questions | 20 min |

### Bucket 5 — Low weightage, high theory — **skip until 2028**
| Topic | Decision |
|---|---|
| TOC: decidability, undecidability proofs, Rice's theorem | Skip |
| Compiler: code optimisation internals, register allocation | Skim only |
| Group theory beyond standard questions | Skip |
| Calculus beyond maxima/probability | Skip |
| COA: control-unit micro-programming | Skim only |

---

## 5. Time split by bucket

| Bucket | Marks | Share of prep time | Reasoning |
|---|---|---|---|
| 1 | ~70 | **50%** | Highest marks, lowest theory |
| 2 | ~33 | **20%** | Cheap, but must be *learned* once |
| 3 | ~25 | **22%** | Expensive, but 25 marks |
| 4 | ~8 | **5%** | Free marks |
| 5 | ~0–4 | **3%** | Insurance only |
| Review / mocks / error log | — | **always additive** | The multiplier on all of the above |

---

## 6. One-page measure of progress

| Metric | Target by 20 Dec | Target by 26 Jan | Target by 5 Feb |
|---|---|---|---|
| Full mocks taken | 3 | 8 | 10 |
| Bucket-1 drill sets completed | 10 | 30 | 36 |
| Aptitude 20-Q sets | 15 | 40 | 50 |
| Error-log entries resolved (❌ → ✅) | 40 | 120 | 150 |
| Mock score | 30 | 45 | 50 |

---

*Sources: official GATE 2027 pattern page; KG course curriculum and PYQ claim; BHEL cutoffs from `careers.bhel.in/archives/Cut_Off_ET_2024.pdf`.*
