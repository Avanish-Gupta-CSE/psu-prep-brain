# Learning Plan — 24 Nov 2026 → GATE 6–21 Feb 2027 (ONE plan, time-slotted)

**Why this file exists:** there are already 5+ Java plans (`uco-learning-monk`, `ucorealty-handson`, `JavaBackend`, `uco-realty-v3/05_LEARNING`, `UCO-STACK-RAMP-UP-PLAN.md`) and only 1 module is logged done (13 Nov). The gap is a hand-holding loop and realistic time slots. This is the single spine. Do not write more plans.

## 0. Rules
1. **Sleep floor (non-negotiable): lights out by 12:00 (ideal days 11:30), wake 5:15.** The old pattern (sleep 1–2 am, wake 4:30) is only ~3 h of sleep. That worsens panic and wipes out what you study. A smaller plan with sleep beats a bigger plan without it.
2. **Missed slot = skip it, never "catch up".** Next slot resumes from the log.
3. **Priority:** NFL (5 Dec) > NSPCL interview > Java > GATE depth.
4. **Honest GATE target:** Feb 2027 is a rehearsal (stretch ~40 marks); the real attempt is GATE 2028. Aptitude is the cheapest marks (IOCL 10/50, NFL 30/50).
5. **Phone is a study tool in dead time** (commute, lunch, queue, relaxation); the laptop is for typing and mocks.

## 1. Daily time templates (inferred from your message; adjust after a week)
| Slot | Ideal day (home 6:30–7:00) | Worst day (home ~9:00) | Use |
|---|---|---|---|
| **5:15–7:30 morning** | 2 h focus | 2 h focus | **Hardest thinking.** Start with a 10-min fixed task (no phone scrolling) so the light-panic has something to hold on to. Java concept + first typing task, or a GATE concept. |
| **Commute (both ways)** | phone | phone | Flashcards (formulas, OS/DBMS/CN facts), 10-Q aptitude sets, 1 Java "predict the output" quiz. |
| **Lunch / small breaks** | 10–15 min | 10–15 min | 5 flashcards or 5 aptitude Qs. |
| **After dinner** | 8:00–11:15 (2.5 h focus) | 10:00–11:45 (1.5 h focus) | Laptop: Java build task OR PYQ block (see weekly pattern). |
| **Lights out** | 11:30 | 12:00 | — |
| **Focused total** | **~4.5 h + 45 min phone** | **~3.5 h + 45 min phone** | |

**Gym (later, 5 × 1.5 h):** it replaces the after-dinner block, never sleep. Best on 3 mornings (5:30–7:00) if the gym is open then, because exercise helps panic. Evening Java moves to the free days. Total hours drop ~7 h/week; the plan still holds.

## 2. Weekly pattern (weekdays)
| Day | Morning (2 h) | After dinner |
|---|---|---|
| **Mon** | Java session (concept + typing) | PYQ set: DBMS/SQL |
| **Tue** | GATE concept + 20 PYQs: OS | Aptitude 40 min + CN 40 min |
| **Wed** | Java session | PYQ set: DSA/Algo |
| **Thu** | GATE concept + 20 PYQs: CN or DBMS | Java: re-type Mon/Wed task from memory (reconstruction) |
| **Fri** | Aptitude timed set + review | Light: weak-area log + flashcard clean-up |
Worst day = do only the morning block + 40 min of the evening block.

## 3. Full days (≈21 between now and 21 Feb)
Off-days: **Sundays** 29 Nov · 6, 13, 20, 27 Dec · 3, 10, 17, 24, 31 Jan · 7, 14, 21 Feb. **2nd/4th Saturdays** 28 Nov · 12, 26 Dec · 9, 23 Jan · 13 Feb. **Holidays (verify against the bank list):** Fri 25 Dec, Tue 26 Jan. Working Saturdays (1st/3rd/5th): treat as a worst-day template.

**Full-day template (target 7–8 h focused, cap there):** 5:30–8:00 Java build · 9:30–12:30 **mock/sectional (timed)** · lunch + rest · 2:30–4:30 mock analysis (✅/🟡/❌) · 5:30–7:30 Java or concept fix · evening free. Walk 20 min in the middle.

## 4. Java / Spring Boot — tutor loop (Claude hand-holds)
Session = 30–45 min: I explain one concept in ≤10 lines → you **type** a small task (no paste) → run it, paste output/error → I ask 2 "predict what happens" questions → one line in `uco-learning-monk/LEARNING_LOG.md`.

| App | Build | Concepts | Sessions |
|---|---|---|---|
| **1. Hello API** | `GET /hello`, `GET /notes` from an in-memory List | Boot app, controller, JSON, DI, logs | 2 |
| **2. Notes CRUD** | H2 + JPA create/read/update/delete | Entity, repository, service, `@Transactional`, generated SQL | 3 |
| **3. Safe Notes** | Validation, error handler, JUnit/MockMvc | `@Valid`, `@ControllerAdvice`, 1 Mockito test | 2 |
| **4. Mini maker–checker** | MAKER/CHECKER roles, draft → approve, audit log | Security basics, workflow status | 3–4 |
| **Bridge** | Trace 2 real UCO Realty requests | JSP + Oracle + maker–checker in real code | 4 |
Real stack = Spring Boot + **JSP + Oracle**, Java 25 (trust the repo, not the older React/JWT plan). **Version rule:** generate each app from Spring Initializr pinned to the repo's Boot version; `jakarta.*` not `javax.*`.
**Done =** rebuild App 2 from a blank folder in 60 min, explain every line, trace one real request without notes.

## 5. Calendar
| Dates | Focus | Java |
|---|---|---|
| **24 Nov – 4 Dec** (+Sat 28 Nov off, Sun 29 Nov full) | **NFL:** DBMS, OS, CN, DSA + 30-Q aptitude drills. NFL-pattern mock Sun 29 Nov. | Apps 1–2 (morning, 3×/wk) |
| **Thu 4 – Sat 5 Dec** | NFL travel + exam (CL by 27 Nov). Only flashcards on 4 Dec. | none |
| **6 – 20 Dec** | **NSPCL interview prep** (`Notes/NSPCL/`, resume stories, ERP/IT basics); NFL result watch | App 3 |
| **21 Dec – 3 Jan** | NSPCL interview window (late Dec / early Jan); NOC email when call letter lands; light GATE | App 4 |
| **4 Jan – 5 Feb** | GATE depth: Algo/DS/OS/DBMS/CN PYQs; **full GATE-pattern mock each Sunday**; weak-area log | Bridge sessions (2×/wk) |
| **6 – 21 Feb** | **GATE 2027 (rehearsal)** — log every weak topic for 2028 | maintenance 20 min/day |

## 6. Weekly check (Sunday, 5 min)
Hours done vs plan · one win · one gap. If under 50% for two weeks, shrink the plan and do not add anything.

## 7. Phone toolkit (to build next, if wanted)
Flashcard deck (OS/DBMS/CN/DSA facts, SQL traps, Java vocab) as a phone-friendly quiz page; a 10-Q aptitude set generator. Keep every card ≤ 2 lines.

---

# §8 — SUPERSEDES §1 (daily slots) and §4 (Java apps) — updated 24 Nov late

## 8.1 The only daily schedule (stop deciding, just follow this)
| Time | What | Why |
|---|---|---|
| **5:30–6:45** | **Block A (75 min): GATE/PSU concept + 20 PYQs** (subject of the day) | Fresh brain = hardest topic. |
| **6:45–7:00** | Tea / breakfast, no phone news | Reset. |
| **7:00–8:15** | **Block B (75 min): Java/JSP typing** (Mon/Wed/Fri) or **Aptitude + review** (Tue/Thu) | Typing tasks need a clear head. |
| **8:15–9:00** | Dress, leave. Phone: 10 flashcards. | — |
| **Commute / lunch (phone)** | Flashcards, 10-Q aptitude, Java "predict the output" | Free hours. |
| **Night, ideal day: 8:00–10:30 · worst day: 10:00–11:30** | **Block C (≥60 min): re-do what Block A got wrong + 1 timed 20-Q set** | Repeat = memory. |
| **Lights out 11:30–12:00** | — | Protects the 5:30 brain and the panic. |
- **Minimum day (panic day):** Block A only (75 min). That counts as a win. Never zero.
- **Gym later** replaces Block C, not sleep.
- **Subject of the day:** Mon DBMS/SQL · Tue OS · Wed DSA/Algo · Thu CN · Fri Aptitude · Sat/Sun mocks. (Until 5 Dec: NFL syllabus first.)

## 8.2 What to study — the short list (stop worrying about the rest)
**GATE/PSU CBT (80% of marks come from these, in this order):**
1. **Aptitude + reasoning** (cheapest marks; IOCL 10/50 killed a selection)
2. **DBMS + SQL**, 3. **OS**, 4. **CN**, 5. **DSA + Algo**, 6. **C/Java/OOP**, 7. Digital logic basics, 8. COA basics
**Skip until 2028:** TOC proofs, compiler optimisation, advanced COA, EngMath beyond probability.
**Interview (NSPCL, Dec/Jan):** your resume stories, DBMS/SQL, OS basics, ERP/IT basics, "why leave a bank for a PSU" (answer: technical growth + role fit — not "I hate the bank").

## 8.3 Java track REPLACED — it must match YOUR real code
Real repo (`uco-realty-v3`): **Spring Boot 4.1.2, Java 25, two modules** (`UcoRealty` public site, `UcoRealtyStaff` maker–checker), **67 JSPs, 16 CSS, 29 JS**, controllers like `ProjectWorkflowController`, `LeadsController`. So the apps are **server-rendered JSP pages**, not REST-only.
| App | Build (typed by you) | You learn | Sessions |
|---|---|---|---|
| **1. Hello page** | Boot + JSP: a `/hello` page showing a list | Controller → Model → JSP, JSTL `<c:forEach>`, EL `${}` | 2 |
| **2. Notes form** | Form to add/list notes (H2 DB, JPA) | Form POST, validation messages in JSP, repository | 3 |
| **3. Styled screen** | Same page with CSS layout + small JS (table filter, form check) | CSS grid/flex basics, DOM + `fetch`, include header/footer fragments | 2 |
| **4. Mini maker–checker** | Maker drafts, Checker approves, audit list | Roles, status workflow, session check — your real feature | 3–4 |
| **Bridge** | Trace `project-form.jsp` → `ProjectWorkflowController` → service → table | Your real code, with a map | 4 |
Version rule: check the Boot version in the repo's `pom.xml` (4.1.2) before copying any snippet; Boot 4 + Java 25 are new, many tutorials are older.

## 8.4 Exit target: out of UCO by March 2028 — honest answer
**Possible, not guaranteed. Make "offer letter in hand by Mar 2028" the target.** Sept 2028 bond is only a ₹2L price, so a Mar 2028 exit just means paying it.
- **GATE 2028 cannot be the route** (exam Feb 2028, result Mar 2028, PSU ET hiring Apr–Dec 2028). Use it as a backup.
- **The routes that can land by Mar 2028:** (1) **PSU direct-CBT exams in 2027** (NSPCL-type, NFL-type, ISRO, CIL, CONCOR, BHEL, etc.; ~6–9 attempts a year, you already clear stage-1 often). (2) **GATE 2027 (Feb)** score for ET cycles Apr–Dec 2027, only if the score improves a lot. (3) **Corporate switch** (the master-plan hybrid: ₹16–19L). Run all three.
- **Age check (inferred from 26y5m on 16 Sep 2026 → born ~Mar/Apr 2000):** age 28 in Mar 2028; most PSU CS posts allow OBC up to ~30–33. Time is not as tight as it feels; the clock is the application cycles, not your age.
- **Milestones:** Dec 2026 NFL + NSPCL interview · Feb 2027 GATE (rehearsal) · Mar 2027 G6 decision gate · Apr–Dec 2027 apply to every CS/IT notification, target 8–10 CBTs and 5+ interviews · **Q1 2028 offer letter** · resign only with the letter in hand.

---

# §9 — THE CAMPAIGN (25 Nov 2026) — supersedes §8.1 Block B, §8.3 (Java track) and the "Feb 2027 = rehearsal" line in §0/§5

**Decision (user, 25 Nov):** all-out, no stop until **(1) a PSU offer letter** or **(2) GATE 2028 cracked**. Java is learned **at the office through real tasks**, not in study blocks. Focus = GATE + NSPCL interview (ERP-heavy).

## 9.1 Facts (Confirmed from user-pasted notices)
- NSPCL Advt 01/2026: interview put in **abeyance 04 Nov**; email of 25 Nov says interview **last week of Dec 2026 / first week of Jan 2027 (tentative)**; exact dates to follow by email. The "23.11.2026" on the provisional list is stale.
- 2 seats (UR 1, OBC-NCL 1); user listed #10 of 10; final = 85% test + 15% interview (min interview mark). Odds ~5–8% (Inferred; shortlist likely merit-ordered per the 2024 comparison).
- Shortlisted syllabus: C/Python/OOP · DS · Algo · OS · DBMS · CN · Web (HTML, CSS, MVC, HTTP) · **ERP architecture & enterprise systems** · Cyber Security.

## 9.2 Finish lines and honesty rules
- "No regret" = **process**, not result: weekly hours, PYQs done, mocks analysed.
- GATE 2028 "cracked" = score ≥ previous year's PowerGrid/NTPC-type OBC-NCL cutoff (Inferred 57–70 marks; re-check official cutoffs). Checkpoints: GATE 2027 ≥ 45 · mock avg ≥ 55 by Sep 2027 · ≥ 65 by Jan 2028.
- Bond timing: GATE 2028 result Mar 2028 → ET hiring Apr–Dec 2028; UCO bond/probation clears ~Sept 2028, so GATE 2028 is the clean route whatever the dates; 2027 CBTs are the faster bonus routes.
- Staying power: one half-day off/week; sleep floor 11:30–12:00 → 5:15; panic day = Block A only; <50% hours for 2 weeks → shrink, never add; **doctor visit for the panic attacks this week.**

## 9.3 Daily schedule
| Time | What |
|---|---|
| 5:30–6:45 | **Block A** — subject of the day, concept + 20 PYQs (Mon DBMS · Tue OS · Wed DSA/Algo · Thu CN · Fri Aptitude) |
| 7:00–8:15 | **Block B** — Mon/Wed/Fri: second GATE subject (C/OOP, digital logic, COA basics, then rotate) + **30 min ERP**. Tue/Thu: **60 min ERP / interview topic** + 10 aptitude |
| Commute / lunch | 10 flashcards, 10 aptitude Qs, one "explain aloud" question |
| Night ≥ 60 min | Redo Block A's wrong answers + one timed 20-Q set |
| Weekend | 3 h timed mock + analysis (✅/🟡/❌) + **2 h ERP** (until the interview) |

## 9.4 ERP track (centre of gravity for NSPCL: post is "IT/ERP")
- ~25 h by 20 Dec. **Step 0 (this week): write every ERP/enterprise-systems question remembered from the 25 Oct paper** into `Notes/NSPCL/NSPCL-Interview-Bank.md` §A (reveals weighting and style).
- Content map (Inferred; assume SAP, confirm what NSPCL runs): what ERP is · 3-tier architecture, R/3 → ECC → S/4HANA, DEV→QAS→PRD landscape, transports · modules with power-plant examples (FI/CO, MM, SD, PP, **PM**, HCM, PS, QM) · master vs transaction data, org structure, P2P / O2C flows · implementation (ASAP/Activate, blueprint, config vs customisation, data migration, UAT, cutover, change management, failures) · technical basics (roles/authorisations, backup/DR, IDoc/BAPI/RFC/OData, ABAP basics) · enterprise systems (CRM, SCM, HRMS, BI, cloud vs on-prem, Oracle EBS) · bridge story: UCO Realty maker–checker ≈ ERP approval workflow.
- Free sources: openSAP, SAP Learning "Discover SAP", S/4HANA trial/Fiori demo (verify availability). NotebookLM on transcripts for commute audio.
- **Output by 20 Dec:** 3-page ERP sheet, 40 oral Qs, 2 scenario answers rehearsed aloud.

## 9.5 Calendar
| Dates | Focus |
|---|---|
| 25 Nov – 4 Dec | NFL sprint; ERP slot daily; CL for Sat 5 Dec filed by Fri 27 Nov; NFL mock Sun 29 Nov |
| 6 – 20 Dec | GATE 70% + NSPCL 30%: Interview topics (stories → AI-assisted Java defence → SQL → OS/C/OOP → CN → Web/MVC → **Cyber security** → ERP checkpoint → HR round → mock #1). Mocks #2 ~14 Dec, #3 ~20 Dec (ChatGPT voice, record; Claude critiques transcript) |
| 21 Dec – call date | NOC email to HO HRD with call letter + CL; light GATE; flashcards, stories, sleep in the final week |
| 4 Jan – 5 Feb 2027 | GATE depth (aptitude daily, DBMS, OS, CN, DSA/Algo, C, DL, COA, probability); Sunday GATE mock |
| Feb 2027 | GATE 2027 — real attempt, target 45–55 (stretch) |
| Mar – Dec 2027 | Every CS/IT PSU CBT (target 8–10) + second pass of core subjects + weak-area drills; quarterly check on corporate-switch fallback |
| Jan 2028 | Mock peak: 2 full mocks/week |
| Feb 2028 | GATE 2028 |
| Mar – Dec 2028 | Results, applications, interviews; stop only at an offer |
Monthly review (30 min): mock trend, weak list, calendar, what to cut.

## 9.6 Tools — one job each
Claude Pro = tutor + critic of mock-interview transcripts · ChatGPT Go = voice mock interviewer, flashcard/aptitude set generator · Gemini + NotebookLM = PYQ/notes quizzes + commute audio overviews · opencode/MiniMax = Java at the office only. Spend (Inferred, unchecked prices): one full GATE test series + one PYQ source, cap ~₹8k; skip crash courses.

## 9.7 Java at the office
Use real tasks as the study: read and trace every AI-generated change, be ready to explain it to the AGM; 15 min/day of "why did this work" notes into `uco-learning-monk/LEARNING_LOG.md`. Not in study blocks.
