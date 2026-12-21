# How to Build a `.brain/` — a portable memory layer for any project

> **What this is:** a vendor-neutral spec for a folder of plain Markdown that lets *any* agent (Claude Code, Codex, Cursor, opencode, Gemini CLI) pick up a project cold and act correctly — without you re-explaining your life every session.
> **Scope:** generic. It works for a job hunt, a thesis, a business, a codebase, a fitness plan. This repo (PSU-Prep) is just one instance of it.
> **Rule of thumb:** the test of a good `.brain/` is *"a stranger agent, given only this folder, does not ask a question I have already answered."*

---

## 1. The one idea

An agent's context dies at the end of a session. A `.brain/` is the **external, human-readable, boring** replacement for that context.

| Property | Why it matters |
|---|---|
| **Plain Markdown, no database** | Readable by you, by any model, by `grep`, by Obsidian, in 5 years. No lock-in. |
| **Lives in the repo next to the work** | Travels with the work; versioned by git; no sync job. |
| **Append-and-date, never rewrite** | History is the asset. Rewriting destroys the audit trail that makes the memory trustworthy. |
| **One canonical answer per question** | Two sources of truth = the agent believes the stale one. |
| **Every claim carries a confidence tag** | Prevents an agent's guess from hardening into your plan. |
| **A single resume point** | The agent reads *one* file first and knows where the project stands. |

**Mental model:** `.brain/` is not notes. It is a **state machine** — "where are we, what is true, what happens next" — plus an **append-only log** of how we got here.

---

## 2. The five file types every `.brain/` needs

Every durable project memory reduces to five jobs. Name the files whatever you like; keep the jobs distinct.

| Job | Typical filename | Contains | Write frequency |
|---|---|---|---|
| **Resume point** | `NextSteps.md` | The live "read this first" block: current phase, the next 1–3 actions with dates, open unknowns. Newest block at the **top**. | Every session that changes priorities |
| **Contract** | `AGENTS.md` (repo root) | The rules of engagement: role, hard rules, read-order, content boundaries, write-back duties, tone. | Rarely — it is a constitution |
| **State of the world** | `Tracker.md` / `ExamTracker.md` / `Roadmap.md` | Every live item with date, status, and evidence. The "is it still true?" file. | Whenever a fact changes |
| **Log** | `Progress.md` | Dated, append-only: what happened, what was decided, what it cost, what broke. | Every working session |
| **Depth** | `WeakAreas.md` / `Notes/` / `Research/` | The detail that would otherwise bloat the state files. | As knowledge accumulates |
| **Index** | `README.md` | The map + how to use the folder. Prevents the folder from becoming archaeology. | When structure changes |

Optional but high-value: `Decision-Audit.md` (why a big choice was made, so no agent re-litigates it), `Playbooks/` (repeatable procedures), `Glossary.md` (domain words an agent will otherwise misuse).

---

## 3. Bootstrap: 60 minutes, seven steps

| # | Step | Output |
|---|---|---|
| 1 | **Write the contract first** (`AGENTS.md`). Role, 8–12 hard rules, read-order, what the agent may/may not touch. | Root `AGENTS.md` |
| 2 | **List the live items**, not the history. Every open deadline/decision/task, one row each: item · date · status · evidence · owner. | `Tracker.md` |
| 3 | **Write the resume point.** Current phase in 3 lines; next 3 actions with dates; the top 3 unknowns. | `NextSteps.md` |
| 4 | **Split stable from volatile.** Stable facts (who you are, constraints, resources, irreversible decisions) → `Profile.md` / `Decisions.md`. Volatile → the tracker. | 2 files |
| 5 | **Create the log** with one honest entry for today. Empty logs never get written to. | `Progress.md` |
| 6 | **Write the index** (`README.md`): the file map with purpose + write frequency, and the "read first this order" list. | `README.md` |
| 7 | **Tag everything.** Go back over 1–6 and mark each claim `Confirmed` / `Inferred` / `Unverified`. Undated, untagged memory is a liability. | All files |

Then run a **cold-start test**: open a brand-new agent session with no history and only the instruction *"read `.brain/README.md` and `.brain/NextSteps.md`, then tell me the next three actions and the three biggest unknowns."* If it gets them wrong, the brain is wrong — fix the brain, not the agent.

---

## 4. Templates

### `AGENTS.md` (the contract) — skeleton

```markdown
# <Project> Agent Contract
## Shared State
- `<path>/.brain/` is canonical cross-session memory. Read before acting:
  `NextSteps.md` (§top) → `Tracker.md` → `Decisions.md` → `Progress.md` tail.
- Verify stale claims before acting. If a date has passed, say so and re-anchor.
- Write outcomes back to `.brain/` whenever the state changes.
## Hard Rules        # 8–12, imperative, testable
## Human Rules      # how to treat the person: tone, pacing, consent, safety
## Content Boundaries  # what goes where; what is out of scope
## Sync Rules       # which file updates when X changes
## Writing Style    # tables vs prose, length, tags
```

### `NextSteps.md` — the resume block

```markdown
# Next Steps
Last updated: <date>
## §000 — LIVE RIGHT NOW
One-line phase statement.
| By | Action | Time |
|---|---|---|
## Open unknowns        # what the agent must ASK, not assume
- <question> — because <consequence if assumed wrong>
## Superseded blocks    # older blocks stay, dated, below. Never delete.
```

### `Tracker.md` — one row per live item

```markdown
| Item | Deadline | Status | Evidence | Tag | Next action |
```

### `Progress.md` — append-only session line

```markdown
## <YYYY-MM-DD> — <one-line title>
- Did: …
- Result / numbers: …
- Decided: …
- Next: …
```

### `Decisions.md` — stop the re-litigation

```markdown
## <date> — <decision>
Chosen: … | Rejected: … | Because: … | Re-open only if: … | Tag: …
```

---

## 5. The six rules that keep it alive

| Rule | Failure it prevents |
|---|---|
| **Resume point is exactly one block, at the top** | Agent reads the fifth-best summary and re-plans a stale sprint. |
| **Append, date, tag — never rewrite** | "Why did we decide that?" becomes unanswerable; an agent silently deletes real constraints. |
| **One fact, one home** | Two contradicting cutoffs/dates; the agent quotes whichever it read first. |
| **State ≠ history** | `Tracker.md` becomes 5,000 lines nobody reads. Push depth to `Notes/`, keep the tracker scannable. |
| **Every source separated from every guess** | An `Inferred` number calcifies into a "confirmed" plan after two sessions. |
| **Prune by archiving, not deleting** | You lose the reasoning behind a decision and pay for it again. |

**Anti-patterns to refuse:** a `.brain/` that only grows (no archive folder) · a second "plan" file competing with the first · undated entries · AI-written essays instead of tables · storing secrets/credentials · per-agent memory (Claude memory, Cursor rules, ChatGPT memory) diverging from `.brain/` — **make `.brain/` the source and point every tool at it.**

---

## 6. How an agent should use it (put this in the contract)

1. **Read** in the fixed order; note the date of the newest block.
2. **Check** the "live items" for anything whose date has passed — say it out loud.
3. **Ask** the open unknowns. Never fill a gap with an assumption, and never present an assumption as fact.
4. **Work** inside the boundaries; don't touch closed/archived material.
5. **Write back** in the same session: new block on top of `NextSteps.md`, one line in `Progress.md`, update the tracker if a fact moved.
6. **Say what changed** in the brain, in one or two lines, at the end of the reply.

---

## 7. Copy-paste prompt to bootstrap a `.brain/` in a new project

```text
You are setting up a memory layer for this project at `.brain/`. Do not write code.

Step 1 — read whatever exists (README, notes, git log, open issues).
Step 2 — create `.brain/` with: README.md (index + how to use), NextSteps.md
(live resume block + open unknowns), Tracker.md (one row per live item with
date/status/evidence), Decisions.md (irreversible choices + "re-open only if"),
Progress.md (one honest entry dated today).
Step 3 — write/refresh `AGENTS.md` at the repo root: role, 10 hard rules,
read-order, content boundaries, sync rules, writing style.
Step 4 — tag every claim Confirmed / Inferred / Unverified, and put a date on
every block. Append-only from now on: never delete a block, add a new dated one.
Step 5 — ask me the 3 questions you had to guess at, then stop.
Output the file map as one table.
```

---

## 8. Worked example — this repo

`.brain/` here is the exam-campaign instance of the spec above:

| Spec job | Here |
|---|---|
| Contract | `AGENTS.md` (repo root) |
| Resume point | `.brain/NextSteps.md` — §000 is the live block; older dates sit below it |
| State | `.brain/ExamTracker.md`, `.brain/TrackedJobs.md`, `.brain/APPLY-LIST-11-DEC-2026.md` |
| Decisions | `.brain/UCO-BANK-DECISION-AUDIT.md`, `.brain/GATE-DECISION-MODEL.md`, `LEARNING-PLAN-NOV26-FEB27.md` §9 |
| Log | `.brain/Progress.md`, `.brain/MockTestLog.md`, `.brain/CONVERSATION-LOG-24-25-NOV-2026.md` |
| Depth | `.brain/WeakAreas.md`, `Notes/Shared-Core/`, `Notes/<exam>/` |
| Index | `.brain/README.md`, `.brain/QuickReference.md` |
| Handoff to a new agent | `.brain/AGENT-HANDOFF-PROMPT-13-DEC-2026.md` |

Its weakness — and the thing to fix over time — is size: `Progress.md` is ~140 KB and `NextSteps.md` is ~35 KB. Both should push depth into `Notes/` and `Archive/`, leaving the top of each file short enough to read in a minute.
