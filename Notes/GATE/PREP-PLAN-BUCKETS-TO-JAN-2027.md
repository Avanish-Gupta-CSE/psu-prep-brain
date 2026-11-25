# Prep Plan — 25 Nov 2026 → Feb 2027 (bucket-ordered)

**Built on:** `GATE-2027-OFFICIAL-PATTERN.md` · `GATE-CS-WEIGHTAGE-AND-PYQ-ANALYSIS.md` · `../BHEL/BHEL-ET-2027-INTEL.md`
**Supersedes:** nothing. This sits **inside** `.brain/LEARNING-PLAN-NOV26-FEB27.md` §9 — it does not replace the daily schedule or the wellbeing rules.

---

## 0. The one fact that reorders everything

| Date | Event | Gap |
|---|---|---|
| **5 Dec 2026** | NFL MT re-exam, Bengaluru | — |
| late Dec – early Jan | NSPCL interview (tentative) | — |
| **27 Jan 2027** | **BHEL ET (IT/CS) CBE — 10 seats** | — |
| **~6–21 Feb 2027** | **GATE 2027 CS** | **10–25 days after BHEL** |

**BHEL comes before GATE.** The old calendar treated GATE as the January focus and BHEL as a side application. That is backwards: BHEL has 10 seats and a 5× shortlist, and its syllabus is ~85% GATE CS. **Prep for BHEL, and GATE is the by-product** — then switch to pure-GATE for the last 10 days.

---

## 1. Bucket order (never study in syllabus order again)

| Order | Bucket | Why this order |
|---|---|---|
| 1 | **Numerical, practice-only** | ~70 marks; you lose these to speed, not ignorance |
| 2 | **High weightage, low effort** | ~33 marks; aptitude + Engg Maths + C traces |
| 3 | **Low weightage, low effort** | ~8 marks; cheap insurance |
| 4 | **High weightage, high effort** | ~25 marks; TOC/Compiler/Discrete — only after 1–3 are stable |
| 5 | **Low weightage, high theory** | ~0–4 marks; skip until 2028 |

**Rule:** you may not open a Bucket-4 topic until the Bucket-1 drill for the week is complete. That single rule prevents the classic failure of spending December inside TOC proofs and scoring 35.

---

## 2. Phase table

| Phase | Dates | Primary | Buckets | BHEL/GATE split |
|---|---|---|---|---|
| **P0 — NFL** | 25 Nov – 5 Dec | NFL syllabus; aptitude daily | 1 + aptitude | — |
| **P1 — Base** | 6 – 20 Dec | GATE core + NSPCL interview prep | 1, 2 | GATE 70 / NSPCL 30 |
| **P2 — BHEL run** | 21 Dec – 26 Jan | BHEL-shaped practice | 1, 2, 3, then 4 | **BHEL 70 / GATE 30** |
| **BHEL** | **27 Jan** | The exam | — | — |
| **P3 — GATE sprint** | 28 Jan – 5 Feb | Mocks + Bucket 4 + weak areas | 4, 5 (skim) | **GATE 100** |
| **GATE** | 6–21 Feb | The exam | — | — |

---

## 3. Weekly template (fits Block A / B / C)

| Slot | Mon | Tue | Wed | Thu | Fri | Sat/Sun |
|---|---|---|---|---|---|---|
| **Block A 5:30–6:45** | DBMS numericals | OS numericals | DSA/Algo numericals | CN numericals | **Aptitude timed set** | Mock (3 h) |
| **Block B 7:00–8:15** | COA/DL numericals | Bucket 2 topic | Digital Logic | Bucket 2 topic | English + weak-area fix | Mock analysis |
| **Commute** | 10 flashcards | 10 aptitude | 10 flashcards | 10 aptitude | 10 flashcards | — |
| **Block C night** | Redo ❌ + 20-Q timed | Redo ❌ + 20-Q timed | Redo ❌ + 20-Q timed | Redo ❌ + 20-Q timed | Redo ❌ | Error-log consolidation |

**Non-negotiable:** the ❌ redo at night is what converts a drill into a mark. A drill without the night redo is entertainment.

---

## 4. Week-by-week

| Week | Dates | Bucket-1 drills (Block A) | Bucket-2 focus (Block B) | Checkpoint |
|---|---|---|---|---|
| W1 | 25–29 Nov | OS scheduling · page replacement · **aptitude 20/day** | Aptitude technique + C traces | NFL-pattern mock Sun 29 |
| W2 | 30 Nov – 5 Dec | NFL-shaped: DBMS + CN numericals | — | **NFL exam 5 Dec** |
| W3 | 6–12 Dec | Subnetting · CRC · SQL | Engg Maths: Discrete basics | 1 GATE-pattern mock |
| W4 | 13–19 Dec | Normalisation · schedules · B+ tree | Discrete: graph theory + logic | NSPCL voice mock |
| W5 | 20–26 Dec | Tree/heap/hash · sorting trace | Probability + linear algebra | 1 mock · BHEL application submitted |
| W6 | 27 Dec – 2 Jan | Cache/AMAT · pipelining · K-map | English section drills | 2 mocks |
| W7 | 3–9 Jan | Recurrence · MST/SP trace | Bucket 3 start: TOC DFA/NFA | 2 mocks |
| W8 | 10–16 Jan | Mixed timed sets, 240-mark shaped | Compiler: FIRST/FOLLOW, LL(1) | **2 full mocks ≥ 55%** |
| W9 | 17–23 Jan | Weak-list only | Bucket 4 sweep (IEEE754, inode, DDL) | 1 mock · rest |
| W10 | 24–26 Jan | Light: error log + formula sheet | — | **Taper. Sleep.** |
| — | **27 Jan** | **BHEL CBE** | — | — |
| W11 | 28 Jan – 5 Feb | GATE-pattern mocks daily/alternate | Bucket 4/5 skim, weak areas | 3 mocks ≥ 55 |
| — | **6–21 Feb** | **GATE 2027** | — | — |

---

## 5. What is studied once and counts twice

| Topic | Serves BHEL | Serves GATE | Note |
|---|---|---|---|
| DBMS + SQL | Yes | Yes | Highest overlap |
| OS | Yes | Yes | Numerical identical |
| CN | Yes | Yes | Subnetting identical |
| DSA + Algorithms | Yes | Yes | Same |
| Digital Logic | Yes | Yes | Same |
| COA | Yes | Yes | Same |
| C Programming | Yes | Yes | Same |
| **Aptitude + Reasoning** | Yes (likely ~20–25% of CBE) | Yes (15 marks) | **Do not treat as optional** |
| **English** | Yes (section confirmed) | No | BHEL-only; 20 min/week is enough |
| ERP / enterprise systems | No | No | **NSPCL-only** — do not let it eat January |
| TOC / Compiler | Minimal | 13 marks | GATE-only; park until 28 Jan |
| Engineering Maths | Some | 13 marks | GATE-weighted, BHEL-light |

---

## 6. Speed arithmetic for BHEL

If the CBE is 240 marks (Confirmed) and follows the common 240-question / 180-minute PSU format:

| Metric | Value |
|---|---|
| Seconds per question | **45 s** |
| Sections | Technical + Aptitude + English |
| Implication | Speed is a *section-level* requirement, not a nicety |

**Therefore from W1:** every aptitude set is timed at **45 s/question**, not 60. The GATE habit of 90 s/question will cost you BHEL marks.

---

## 7. Do-not-do list

| Don't | Because |
|---|---|
| Start with TOC or Compiler | 13 marks, highest effort, lowest return |
| Watch lectures to "cover a subject" | 395 h owned vs ~90 h available |
| Buy another course | You own CIL + IOCL + now GATE Guidance |
| Skip aptitude because "it's only 15 marks" | It is 15 GATE + a large BHEL section, and it already cost you IOCL |
| Study Java in study blocks | Office-only, per the standing decision |
| Hunt for BHEL past papers | They do not exist publicly (AD clause 20) |
| Practise at 90 s/question | BHEL needs 45 s |

---

## 8. First action

| When | Action |
|---|---|
| **Today** | **Apply to BHEL** (window opened 25 Nov, closes 28 Dec — do not leave it to January) |
| Today | Confirm which GATE 2027 syllabus items changed |
| This week | Run the Syllabus Hotspots pass and write real numbers into §3 of the weightage file |
