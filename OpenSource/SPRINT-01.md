# Sprint 0 + Sprint 1 — revive first, then one new grow lane

> **Claim-check correction (25 Dec 2026, 21:05 IST):** the "free" issues **Moto #10710**, **Spring Modulith #1048**, and **Ghost #33737** are now covered by open PRs — **#10497**, **#1641**, **#33815** respectively (the PRs mention the issue numbers in title/body; GitHub's "linked PR" UI did not show them). Do **not** take them. The earlier "clean" references below are historical. New scouts are finding replacement issues now.



**Start:** 22 Dec 2026 (Tue) · **Budget:** 4–6 focused h/week · **Board:** [`docs/opensource`](../docs/opensource/index.html) · **Manual:** [CONTRIBUTION-OS.md](CONTRIBUTION-OS.md)
**Reality check:** you have **4 merged external PRs** (Checkstyle ×3, Joplin ×1) and **6 open external PRs** (Rocket.Chat ×4, JSON Schema ×2). This sprint is about turning the open queue into a *merged* PR and restarting the rhythm — not about opening more.

```
S0  22–28 Dec   Audit & choose      → every open PR has a next action; 1 grow lane + 1 backup + one verified-free issue chosen
S1  29 Dec–11 Jan  Revive & land    → ≥1 revived PR gets a maintainer response / merge; first grow-lane issue claimed
```

---

## 1. Sprint 0 — Audit & choose (22–28 Dec)

**Goal:** no new code. Know exactly where each of the 6 open PRs stands, choose one grow lane + one backup, and **verify one free issue** (default: **Moto #10710** or **Spring Modulith #1048** — not Testcontainers #8797, which already has 5 linked PRs).

| Slot (IST) | Time | One card | What to do |
|---|---|---|---|
| **Tue 22 Dec** | 30 min | `oss-008` | Read `PROJECT-SHORTLIST.md` §2 + `research/AVAILABILITY-CHECK.md`; write grow lane + backup in `oss-008` notes. (If undecided: **Moto #10710** or **Spring Modulith #1048**; guard: check comments for claims.) |
| **Thu 24 Dec** | 45 min | `oss-001` | Audit the 6 PRs. For each: mergeable? CI? last human comment? next step? Put it in the card `notes`. Start with `gh auth login` if `gh` is expired. |
| **Sat 26 Dec** | 90 min | `oss-002` | **Rocket.Chat #39643** (closest: CLA signed, inline comment addressed). Check mergeability; rebase on `develop`; run the admin-table tests; post ONE short status comment. |
| **Sun 27 Dec** | 30 min | — | Sprint review: what changed? Move cards honestly. Set the S1 goal: *“Land one revived PR”*. Check notifications; no new repo. |

**If the holiday week eats the week** — only do these three, in order: (1) audit all 6 PRs [45 min], (2) rebase + comment on #39643 [90 min], (3) pick grow lane + backup [30 min]. The rest rolls into S1.

**Audit command cheatsheet** (needs `gh auth login` — the stored token was invalid at audit):

```bash
gh auth status
gh pr view 39643 --repo RocketChat/Rocket.Chat \
  --json number,title,mergeable,mergeStateStatus,statusCheckRollup,reviewDecision,updatedAt,comments
gh pr view 39643 --repo RocketChat/Rocket.Chat --web      # read the thread in the browser
gh pr checks 39643 --repo RocketChat/Rocket.Chat
```

Do the same for #39641, #39642, #39644 (`RocketChat/Rocket.Chat`) and #210 (`json-schema-org/tour`), #2171 (`json-schema-org/website`). Write results + date in the card `notes`.

**S0 exit:** every open PR has a next action; `oss-008` has a grow lane + backup; board reflects reality.

---

> **25 Dec stack-match update:** for the specific ask (TypeScript + React + Node + SQL + Docker + logs + CI/CD + cloud), use [STACK-MATCH.md](STACK-MATCH.md): **ClickStack #4027** (logs-first default; #4016 is reporter-claimed — skip) or **Ghost #33737** (Knex-exact fallback). They replace the Moto/Spring Modulith defaults below **if** the stack-match is your focus. Comment first; issues are pre-triage.

## 2. Sprint 1 — Revive & land (29 Dec 2026 – 11 Jan 2027)

**Goal (one sentence):** *“Land one revived Rocket.Chat PR (or get a clear maintainer answer) and make the first real move in the chosen grow lane.”*
WIP limit: 1 card `in_progress` + 1 `pr_open`. Don’t start a second grow-lane issue until the first is claimed / in review.

| Slot (IST) | Time | Card | What to do |
|---|---|---|---|
| **Tue 29 Dec** 20:00–20:45 | 45 min | `oss-003` | **#39642** (easiest diff, +7/−2): rebase `fix/issue-39493-sectionblock-missing-context` on `develop`; run the SectionBlock tests; post a short status comment. |
| **Thu 31 Dec** 20:00–20:45 | 45 min | `oss-004` / `oss-011` | **#39644** Escape-key fix: rebase, verify behaviour, run test; then read **Checkstyle #21417** thread (approved GFI) and comment to claim if it is still free. |
| **Sat 2 Jan** 10:00–11:30 | 90 min | `oss-026` / `oss-022` *(+ `oss-027`)* | Clean grow-lane first move — default **Moto #10710** or **Spring Modulith #1048**: read thread + CONTRIBUTING, comment to claim, build once, write a plan. Argo #13610 if joining a slice. Do **not** take Testcontainers #8797 (5 linked PRs) or Backstage #35281 (linked PR). |
| **Sun 3 Jan** 19:00–19:30 | 30 min | — | Plan week 2; handle review replies; if any PR got a “no/close”, park it and pick the next. |
| **Tue 5 Jan** 20:00–20:45 | 45 min | `oss-026` / `oss-022` | Reproduce the grow-lane issue; send the Implementer the plan prompt; wait for your own APPROVED; then code. |
| **Thu 7 Jan** 20:00–20:45 | 45 min | `oss-026` / `oss-022` | Smallest change + tests; run lint/typecheck/test; record exact commands + output. |
| **Sat 9 Jan** 10:00–11:30 | 90 min | `oss-026` / `oss-022` / `oss-028` | Self-review (Reviewer prompt) → open PR (you, not the agent). Finish any review replies. Optional warm-up: scan Checkstyle `approved` issues + claim a free one — **not #21417**. |
| **Sun 10 Jan** 19:00–19:30 | 30 min | `oss-015` → in S2 | Retro: done vs carried; skill-log rows (only merged work); set S2 goal. |

**If you get only 3 blocks in S1:** (1) rebase + comment on #39643 or #39642 [45 min], (2) claim the grow-lane issue [45 min], (3) get the grow-lane issue reproduced + plan approved [60 min]. Do not start a fifth Rocket.Chat PR. Do not add a second grow repo.

### 2.1 Rebase recipe (do it in your personal fork; personal git identity)

```bash
# once
git clone https://github.com/Avanish-Gupta-CSE/Rocket.Chat.git rocket-chat-oss
cd rocket-chat-oss
git remote add upstream https://github.com/RocketChat/Rocket.Chat.git
git fetch upstream develop

# per PR
git checkout fix/issue-39521-missing-error-state-tables   # PR #39643 branch
git rebase upstream/develop                               # resolve conflicts with the smallest possible edit
# run the narrow test for the package you touched; then:
git push --force-with-lease origin fix/issue-39521-missing-error-state-tables
```

JSON Schema: same idea against `https://github.com/json-schema-org/tour` / `website` (`main`). Check the PR still applies — 10 months is long.

### 2.2 Comment templates (read, adapt, then post yourself — never let an agent post)

**Rocket.Chat status bump (on one PR at a time, after rebase + tests):**

> Hi @maintainers — this PR (#39643) is still open and I’ve rebased it onto current `develop`; the admin-table tests pass locally (`<command>` → `<result>`). The CLA is signed and the earlier review comment is addressed. Could a maintainer take a look when you have a moment? Happy to adjust if the approach no longer matches current `develop`. Thanks!

**JSON Schema tour #210 (one nudge, then park):**

> Hi — checking in once more on #210. The review feedback from @jdesrosiers was addressed in c3755b4 and the PR is still mergeable against `main`. Is there anything else you’d like changed before a maintainer review? Thanks!

Call-out: the PRs have been quiet for ~9 months; a single concise status comment after a rebase is reasonable. Do not ping daily, do not @-mention multiple maintainers, and don’t re-open old threads with “any update?”. If no reply within ~2 weeks, park with a note.

### 2.3 Clean-start options (verified 22 Dec 2026)

**Do not** use the old "default Testcontainers #8797" — it has **5 open linked PRs**. Most labelled GFIs from the first research pass are claimed. The clean options are:

- **Moto #10710** (Python/AWS; open, unassigned, 0 comments, created 11 Dec 2026) — comment first to confirm; add failing pytest; fix; run targeted SQS tests. **Cleanest new-repo lead.**
- **Spring Modulith #1048** (Java/Spring; maintainer says he would happily accept a contribution) — Maven-site docs integration; S–M.
- **Argo Workflows #13610** — join one unclaimed slice of the test refactor; read the checklist + latest comments; one-file-per-PR.
- **Apache Airflow #21900 / #46293** — read the thread, propose a fix; heavy Breeze env; only after a maintainer agrees.
- **Checkstyle (warm)** — scan `approved` (191 open, no assignee, no linked PR), **read comments** (fresh ones we checked were claimed); never use #21417 (mega-issue, merged PR, dozens of file claims).

Full claim-check + rejected list: [`research/AVAILABILITY-CHECK.md`](research/AVAILABILITY-CHECK.md). **Before coding:** issue open + unassigned + no linked PR + no claim comment; comment your plan; read the whole thread; run the build once. **One issue per PR; smallest diff; tests; DCO/CLA rules per repo.**

---

## 3. Definition of done for these sprints

- [ ] 6 open PRs audited: mergeable, CI, last human review, next action — recorded in `board.json`/notes.
- [ ] `oss-008` has a grow lane + backup, one-line why.
- [ ] ≥1 revived PR has a fresh maintainer response **or** a merge (or is closed gracefully with a note).
- [ ] Grow lane: issue claimed + reproduced + plan approved (and PR opened if time allows).
- [ ] Board statuses match reality; WIP never >2; `SKILL-LOG.md` has a row for any merge.
- [ ] Zero bank code/data/devices/network used; all comments/PRs posted by you personally.

**Not done (so don’t say it is):** “opened 5 PRs”, “replied every day”, “contributed to 3 new repos”. One solid revive beats a pile of open tabs.

---

## 4. Quick links

- [Open PR revive queue](OPEN-PRS.md) · [Shortlist](PROJECT-SHORTLIST.md) · [Availability check](research/AVAILABILITY-CHECK.md) · [Contribution OS](CONTRIBUTION-OS.md) · [Skill log](SKILL-LOG.md) · [board.json](board.json)
- Visual board: [`docs/opensource/index.html`](../docs/opensource/index.html) · hosted: https://avanish-gupta-cse.github.io/psu-prep-brain/opensource/ (after pushing `main`; Pages may take a minute)
- Agents: [oss-scout](../.github/agents/oss-scout.agent.md) · [oss-implementer](../.github/agents/oss-implementer.agent.md) · [oss-reviewer](../.github/agents/oss-reviewer.agent.md)

*Last updated: 22 Dec 2026.*
