# Contribution OS — Open Source as a Long Game

> **Owner:** Avanish Kumar Gupta · **Mode:** private individual, personal time/accounts · **Start:** 22 Dec 2026
> **Budget:** 4–6 focused h/week · **Sprints:** 2 weeks · **WIP:** 2
> **Source of truth:** [`OpenSource/board.json`](board.json) · **Visual board:** [`docs/opensource/index.html`](../docs/opensource/index.html) (Export/Import JSON lives in the page)
>
> **Start here (22 Dec 2026):** you are not starting from zero — you already have **4 merged external PRs** (Checkstyle ×3, Joplin ×1) and **6 open external PRs** (Rocket.Chat ×4, JSON Schema ×2) from Jan–Mar 2026. **Sprint 0–1 are revive-first**: see [`OPEN-PRS.md`](OPEN-PRS.md) and [`SPRINT-01.md`](SPRINT-01.md). The "first PR" ramp below applies from Sprint 2 onward, in the chosen grow repo.

## 0. North star

- Open source here is for **skill maintenance, reputation, and giving back** — not volume. **1 primary repo + 1 backup**; stay in the primary for **at least 2 sprints** (≈4 weeks) before switching — context compounds, drive-by PRs don't.
- One **merged, well-reviewed PR** per sprint beats five opened PRs. A useful issue comment or a careful review is also a valid sprint outcome. Bank job, probation, family, and health come first. **A zero week is legal** (see §1); the real output is merged PRs, a truthful skill log, and a track record a maintainer would recognise again.
- **Repo shortlist:** the lead's `OpenSource/PROJECT-SHORTLIST.md` (evidence in `OpenSource/research/*.md`) — not this manual — decides the primary and backup repos.

## 1. Time design — built around a 10:00–18:00 bank job

Assumes a **5-day week with weekends** (if a Saturday duty happens, move the Saturday block to Sunday — never replace sleep with OSS).

| Slot | Time (IST) | Min | What happens |
|---|---|---|---|
| Sunday planning | Sun 19:00–19:30 | 30 | Sprint planning + grooming: pick the week's 1 primary, prune the board, run Scout |
| Tuesday block | Tue 20:00–20:45 | 45 | Implementer: reproduce + plan, or first code/tests |
| Thursday block | Thu 20:00–20:45 | 45 | Implementer: code/tests, or respond to review |
| Saturday deep work | Sat 10:00–11:30 | 90 | One uninterrupted build → test → PR-ready diff |
| Flex block | Wed 20:00–20:45 or Sat 11:30–12:15 | 0–45 | Overflow: review replies, CI failures, or a second card only if WIP allows |
| Optional review | Fri 20:30–20:50 | 0–20 | Clear notifications, update evidence, close done cards, skill log |

**Math:** core 3.5 h + one flex 45 min + review 20 min ≈ **4.5 h**; with both flex slots ≈ **5.8 h**. Nothing else is scheduled.

- Start every block with a 2-min board glance (the card's `next_action` is the only thing you work on) and end with a 1-line `notes` update + fresh `next_action`, so the next block starts cold.
- Hard stop at block end. No office laptop, office network, or office hours for OSS (§8).
- **Zero-week fallback** (sick, heavy office week, family): pick one — a docs/test-only PR in the primary repo, or 20 min of board grooming + one Scout run. No new code, no guilt. If even that is too much, skip and leave the card where it is.

| Sprint | Dates | Purpose |
|---|---|---|
| **Sprint 0** | 22–28 Dec 2026 (holiday week) | **Audit & choose** — triage the 6 open PRs, pick 1 primary + 1 backup; no new PRs. |
| **Sprint 1** | 29 Dec 2026 – 11 Jan 2027 | **Revive** — rebase, retest and get a maintainer response on ≥1 open PR (Rocket.Chat first) |
| **Sprint 2** | 12–25 Jan 2027 | First new contribution in the chosen grow repo + backup scouting |
| Sprint 3 | 26 Jan – 8 Feb 2027 | Decided at the 25 Jan retro — stay in the primary unless it has gone cold |

## 2. Scrum, compressed

| Ceremony | When | Min | Output |
|---|---|---|---|
| **Sprint planning + grooming** | Sunday 19:00 | 30 | 1 sprint goal, 1 primary card `ready` → `in_progress`, ≤2 `scouted` cards verified |
| **Async stand-up** | Start of every block | 2 | Board `next_action` + `notes` are the stand-up; no meetings |
| **Sprint review + retro** | Last Sunday of sprint (inside planning) | 20 | Done vs carried over, skill-log row per merged PR, one process tweak |
| **Backlog hygiene** | Inside Sunday planning | — | Delete dead cards, park stale ones, no card without a `next_action` |
| **Scout run** | Saturday or inside Sunday planning | 15–20 | ≤5 `scouted` cards (Scout agent, §6.1) |

Sprint goal format: **"Ship <one PR> in <repo> that <outcome>."** If it names two PRs, it is not a sprint goal.

## 3. The board

**Columns:** `Backlog` → `Scouted` → `Ready` → `In Progress` → `PR Open` → `Done`. **Blocked is a flag/pill, not a column:** keep the status, set the flag, put the reason + next check date in `notes` / `next_action`.

| Column | Meaning | Entry rule | Exit rule |
|---|---|---|---|
| **Backlog** | Idea or lead, not yet verified | One line is enough | Scout verifies it or it is deleted |
| **Scouted** | Agent-verified candidate, not yet triaged | `issue_url` + verification evidence present | Human promotes after DoR |
| **Ready** | DoR met; human chose it for a slot | All DoR boxes checked | Work actually starts (claim posted, branch made) |
| **In Progress** | Branch exists; reproducing/planning/coding | Claimed; plan approved by human | PR opened by human |
| **PR Open** | Human opened the PR; CI/review running | PR URL in `evidence` | PR merged or closed |
| **Done** | Merged (or closed with a recorded reason) | Merge URL + skill-log row recorded | Never re-opened — make a new card |

**WIP limit: 2** — at most **1 card in `in_progress`** (the primary task) + **1 card in `pr_open`** (awaiting review / review follow-up: review replies, CI fix). A PR awaiting review still occupies that slot — never start a second unrelated primary while both are full. A second unrelated card waits in `Ready`.

**Card fields** (`OpenSource/board.json` is the source of truth; the page is a view over it)

| Field | Values / rule |
|---|---|
| `id` | `oss-001`, `oss-002`, … stable, never reused |
| `title` | Imperative: "Fix NPE in /payments when currency is null" |
| `project` / `repo` | Display name / `owner/name` |
| `issue_url` | Exact GitHub issue URL — must be verified open |
| `type` | `docs` · `test` · `bug` · `feature` · `review` · `learning` |
| `size` | `S` ≤ 2 h · `M` 2–4 h · `L` 4–8 h; anything bigger is split before `Ready` |
| `skill_tags` | Lowercase: `java`, `spring`, `ts`, `react`, `python`, `sql`, `k8s`, `observability`, `aws`, `docs` … |
| `status` | `backlog` · `scouted` · `ready` · `in_progress` · `pr_open` · `done` (blocked = flag, not a status) |
| `priority` | `P0` open-PR fire (review comment / CI red → respond ≤48 h) · `P1` this sprint's primary · `P2` next sprint · `P3` parked/learning |
| `sprint` | `S0`, `S1`, `S2`, … or blank for Backlog |
| `owner` | `you` (default — the human is accountable for the card) or `agent` (agent has the current step); agent name goes in `notes` |
| `blocked` | boolean `true`/`false` — blocked is a flag/pill, not a status; reason + next check date in `notes` / `next_action` |
| `next_action` | One concrete verb + object, e.g. "Read `payments/service.py`, reproduce NPE with a test" |
| `notes` | Constraints, maintainer preference, blockers, draft question |
| `evidence` | URLs + dates + exact commands/results: issue verified, repro, test run, PR, merge |
| `completed` | Optional `YYYY-MM-DD`, set when the card moves to `done` (`created` is auto-stamped when a card is added) |

**Blocked:** set `blocked: true` on the card (stays in its current column, e.g. `pr_open` waiting on a maintainer) and put the reason + next check date in `next_action`. Clear the flag when unblocked.

**How the board changes hands:** Scout only proposes (`scouted`). The human promotes to `ready` / `in_progress`, opens the PR, moves to `pr_open`, and to `done` only after merge. Update in the page → **Export JSON** → save as `OpenSource/board.json` → `python3 OpenSource/build_board.py` → commit (or edit JSON directly and re-run the script; **Import JSON** merges by card id). The Chronicler agent may edit JSON only after the human says "apply".

## 4. Definition of Ready — nothing enters `ready` until all are true

- [ ] Issue URL verified **open, unassigned, no linked/open PR** within the last 7 days — also search PR titles/bodies for its number (`gh pr list --repo R --state open --search N`); GitHub's linked-PR UI misses PRs that only mention it in text.
- [ ] Scope agreed with a maintainer in the comments if non-trivial; otherwise the issue clearly says `good first issue` / `help wanted` and states expected behaviour.
- [ ] Polite claim/assignment comment **posted by the human**; nobody else is on it.
- [ ] Acceptance criteria written as ≤5 testable bullets — from the issue, not invented.
- [ ] Repo is active (commit/PR/issue activity in the last ~60 days) and the test path is known.
- [ ] Size is `S` or `M`; an `L` has a written split into `S`/`M` cards.
- [ ] Licence, CLA/DCO, and AI-contribution policy checked (§9); no conflict with bank policy (§8).
- [ ] `next_action` is the first concrete step and fits one block; `skill_tags` set.

## 5. Definition of Done — card moves to `done` only when all are true

- [ ] Issue reproduced **before** the change; reproduction evidence saved (command/output or failing test).
- [ ] Smallest change that fixes the issue; **no unrelated changes**; diff reviewed by the human.
- [ ] Tests added/updated for the bug/feature; **tests, lint, and typecheck pass locally** — exact commands + results in `evidence`.
- [ ] Docs/changelog updated if the repo's `CONTRIBUTING.md` requires it.
- [ ] Branch `fix/123-short-name` or `docs/123-short-name`; commits follow repo style.
- [ ] Human opened the PR; it links the issue (`Fixes #123`), with what/why, before/after, test evidence, risk, and AI-assistance disclosure if the repo asks.
- [ ] CI green, or failures explained in the PR; review comments addressed; maintainer approved and merged.
- [ ] `evidence` holds issue URL, PR URL, merge commit/URL, and test summary.
- [ ] Skill-log row written: learned skills, repo, PR link, what was hard (§11).

## 6. Agent roles, human gates & copy-paste prompts

Agent definitions: [`.github/agents/oss-scout.agent.md`](../.github/agents/oss-scout.agent.md), [`oss-implementer.agent.md`](../.github/agents/oss-implementer.agent.md), [`oss-reviewer.agent.md`](../.github/agents/oss-reviewer.agent.md). Agents read the repo + public issue URLs; they never hold GitHub tokens and never post, push, or open PRs.

| Role | Use it for | When | Human gate |
|---|---|---|---|
| **Scout** | Weekly scan → ≤5 verified candidate cards | Saturday or Sunday planning | Human triages every card; Scout never claims |
| **Implementer** | Reproduce → plan → smallest change + tests → draft PR text | After the human picks a Ready card | Human approves the plan before edits; human pushes/opens the PR |
| **Reviewer** | Self-review diff vs issue, tests, style, secrets, AI-slop, licence/DCO | Before the human opens the PR, and after review comments | Human reads the diff, runs tests, decides ship/fix/drop |
| **Chronicler / Scrum-Master** (manual or chat prompt, no agent file) | Sprint review, board JSON updates, skill-log roll-up, follow-up drafts | End of sprint / 20-min review block | Human approves any board or skill-log edit; human posts all follow-ups |

**Human-only gates — non-negotiable**
1. Human picks the issue and the sprint's single primary.
2. Human posts **every** comment, claim, question, follow-up, review reply, and PR.
3. Human approves the reproduction + plan before the Implementer writes code.
4. Human reads the full diff and runs the test commands before opening the PR.
5. Human signs CLA / DCO (`git commit -s`) and discloses AI help truthfully where asked.
6. Human decides after Reviewer: ship, fix, or park.

### 6.1 Scout prompt (copy-paste)

```text
You are oss-scout. Read OpenSource/CONTRIBUTION-OS.md, OpenSource/board.json, OpenSource/PROJECT-SHORTLIST.md and OpenSource/research/*.md first.
Date: <today>; repos: <owner/repo primary>, <owner/repo backup>; stack lanes to grow: <java/spring, ts/react, ...>; budget 4–6 h/week.
Find up to 5 candidate cards. Verify via each issue URL: OPEN, UNASSIGNED, no linked/open PR, no "I'm on it" comment; repo active (commit/PR in last 60 days). Check CONTRIBUTING.md, licence, CLA/DCO, AI policy. Skip anything already in board.json.
Do not invent URLs, labels, states, names, or dates. Anything not verified this session is "Unverified" and stays out of the cards.
Output: ranked table (id, title, repo, issue_url, type, size, skill_tags, fit why, risk, verification line with date) + one JSON card per pick in exact board fields with status "scouted" + rejected list with reasons + draft clarifying questions for me to post. Read-only: no comments, claims, forks, or PRs.
```

### 6.2 Implementer prompt (copy-paste)

```text
You are oss-implementer. Read OpenSource/CONTRIBUTION-OS.md, then card <oss-xxx> in OpenSource/board.json, the issue at <issue_url> and all its comments, and the repo's CONTRIBUTING.md + AI policy before anything else.
Context pack: repo <owner/name>, fork <me>/<name>, branch <fix/123-short>, acceptance criteria: <...>, commands: <install/test/lint>, constraints: <only touch X; no dependency bumps; timebox 4 h>.
Step 1 — reproduce the issue verbatim with the commands above; paste the actual output. If I cannot reproduce it, stop and tell me.
Step 2 — stop and give me: root cause, files to touch, test plan, exact commands, risks, size estimate. Do NOT edit files yet; wait for my "APPROVED".
Step 3 — only after I approve: make the smallest change + tests, run tests/lint/typecheck, show exact commands and results.
Step 4 — stop before any git push, comment, or PR. Give me diff stat, draft commit message, draft PR title/description (link the issue with "Fixes #<n>", before/after, test evidence, risk, AI disclosure if required) and the exact commands for me to run.
Never push, comment, open a PR, or claim a test passed that you did not run. No unrelated files, no refactors, no formatting sweeps.
```

### 6.3 Reviewer prompt (copy-paste)

```text
You are oss-reviewer. Read OpenSource/CONTRIBUTION-OS.md, card <oss-xxx>, the issue + comments at <issue_url>, the repo's CONTRIBUTING.md and PR template, and 2–3 recently merged PRs for maintainer norms.
Review the working-tree diff (git diff <base>...HEAD) against the implementer's test evidence: <paste test output>.
Check: each acceptance criterion → where satisfied (file:line); unrelated files / formatting noise / debug code / dependency changes; correctness + edge cases; tests actually cover the bug and would fail before the fix; style vs repo norms; secrets; licence headers, DCO sign-off, CLA, AI policy. Flag AI-slop: hallucinated APIs, over-broad try/except, dead code, comment-restating-code, invented references, huge diff for a tiny issue, verbose PR text.
Read-only: do not edit, push, or post. Cite file:line or command output for every finding; if you did not run a command, say "not run — human must run".
Output: verdict (SHIP / FIX FIRST / DROP OR PARK), blocking vs non-blocking findings, acceptance-criteria table, required test runs, draft PR description + risk list, DCO/CLA/licence checklist, and anything I must not claim.
```

### 6.4 Chronicler / Scrum-Master prompt (copy-paste)

```text
You are the Chronicler for my OSS board. Read OpenSource/CONTRIBUTION-OS.md and OpenSource/board.json.
Sprint: <S1, dates>. Inputs: merged/closed PR URLs + test evidence I paste below.
1) Propose exact card patches (status, evidence, next_action, sprint) — change nothing else.
2) Draft skill-log rows: date, card id, repo, PR URL, learned, what was hard, skill_tags.
3) Sprint review: shipped vs carried over, WIP breaches, stale PRs (no response ~2 weeks → one polite follow-up draft, then park), one process tweak.
4) Draft any comment/follow-up text for ME to send; never send it.
Output a JSON patch + markdown; wait for my explicit "apply" before editing board.json or the skill log.
```

## 7. Per-task workflow

```text
Scout → human triage → Implementer (repro + plan) → human approves plan
→ Implementer builds + runs tests → Reviewer self-review → human reads diff + opens PR
→ respond to review → merge → retro + skill log
```

| Step | Owner | Stop / approval gate |
|---|---|---|
| 1. Scout ≤5 candidates, verified | Agent | Human triages; only DoR-complete cards go `ready` |
| 2. Claim the issue (polite comment) | **Human** | No work before the claim is posted; don't claim before you can start |
| 3. Reproduce + plan | Agent | **STOP** — human reads the plan, answers questions, says APPROVED |
| 4. Branch + smallest change + tests | Agent | Human reviews the diff and runs the tests locally |
| 5. Self-review (scope, tests, style, AI-slop, licence/DCO) | Agent | Human fixes or sends back; human decides ship/fix/drop |
| 6. Push, open PR (draft if large); respond to review / fix CI | **Human** (agent drafts fixes) | PR links the issue; AI disclosure per repo policy; human posts every reply; ≤1 polite follow-up per ~2 weeks |
| 7. Merge → verify → retro | Human | Move to `done`, record merge URL + skill log, one tweak |

**Context pack — paste into any Implementer/Reviewer chat**

```text
Repo: owner/name  (fork: me/name, remote: fork)
Issue: https://github.com/owner/name/issues/123
Branch: fix/123-short-name  (base: main)
Acceptance criteria: 1) ... 2) ... 3) ...
Commands: install: <...> | test: <...> | lint: <...> | typecheck: <...>
Constraints: only touch <paths>; no new dependencies; no unrelated refactors; timebox <S/M>; follow CONTRIBUTING.md + AI policy.
Known context: <maintainer preference from comments, related PRs, flaky test notes>
Evidence so far: <repro output / failing test / screenshots>
Card: oss-012 — next_action: <...>
```

**The agent must never:** choose the issue, post anything, push or branch on the remote, open/edit a PR, resolve threads, review others' PRs with AI, sign a CLA, claim tests it did not run, or touch bank/employer material.

## 8. Guardrails

| Area | Hard rule |
|---|---|
| **UCO Bank / employer** | Never use bank code, data, credentials, internal docs, screenshots, tickets, or anything from office devices/network for OSS. Contribute as a **private individual**, in personal time, on personal accounts/devices. No employer email, letterhead, or "on behalf of UCO Bank"; don't claim employer affiliation or endorsement. Check bank conduct/IT policy if in doubt — if in doubt, skip it. |
| **Confidentiality** | Public repos, issues, and docs only. No NDA/client/employer material, no real customer data, no internal URLs. Use synthetic test data. |
| **Licence / CLA / DCO** | Read `LICENSE` and `CONTRIBUTING.md` first. Check for a CLA/CLA-bot or DCO (`git commit -s`); record it on the card. Never sign a CLA on behalf of an employer or without reading it. Respect the repo's AI-contribution policy; skip repos whose licence/CLA you cannot accept as an individual. |
| **AI & honesty** | AI is a tool, not a ghostwriter of claims. Never impersonate a human, say "we" when it is only you, or claim tests/benchmarks/coverage you did not run. Disclose AI assistance when asked or when repo policy requires; use `Assisted-by:` only if the repo asks. No AI review comments, no AI issue spam, no mass-generated PRs, no drive-by typo PRs. |
| **Community** | Follow the Code of Conduct. Don't ping maintainers repeatedly — wait ~7 days, one polite follow-up after ~2 weeks, then park. Don't take assigned issues; don't argue in reviews; no issue squatting. |
| **Security** | Vulnerabilities go through private disclosure (`SECURITY.md` / GitHub Security Advisories), never public issues or PRs. Never commit secrets, tokens, keys, or `.env` — scan the diff. |
| **Money / scope** | No payment for scope creep; don't turn a small issue into paid work. Check bank policy before accepting bounties or gifts. Don't accept "can you also fix…" that doubles the scope — ask for a new issue/card. |

## 9. Licence, CLA & DCO checklist (per repo, before the first PR)

- [ ] `LICENSE` read — permissive (MIT/Apache-2.0/BSD) or copyleft knowingly accepted; licence recorded on the card.
- [ ] `CONTRIBUTING.md` read: branch, commit style, tests, changelog, PR template, review expectations.
- [ ] CLA/CLA-bot or DCO required? Sign as an individual, not the employer. DCO = `git commit -s` with a personal email.
- [ ] AI-contribution policy read; disclose as required.
- [ ] Code of Conduct known; security policy known → private channel for vulnerabilities.
- [ ] Commit identity is personal (name + personal email), never the bank's; no employer domain in commits.

## 10. First-PR etiquette

- A thank-you is not required; a specific, helpful comment beats flattery. Don't open an issue just to say "I want to work on this" without reading it.
- **One issue per PR, small.** Before/after + test evidence, following the repo's commit/PR template and style. Link the issue (`Fixes #123`) only when it truly fixes it.
- Say what changed, why, how you tested it, what you're unsure about, and what you did *not* do — without over-explaining.
- Respond to review like a colleague: thank, ask if unclear, push fixes as new commits unless asked to squash; never argue. Resolve threads only when actually addressed.
- Expect slow reviews — maintainers are volunteers. **Stale after ~2 weeks → one polite follow-up; still no reply → park (`P2`, note it) and move on.**
- If a maintainer says "no" or rewrites the approach, take it gracefully; close/park with a note. A closed PR with a good conversation is not a failure.

## 11. Skill log & evidence

Each `done` card carries `skill_tags` + `evidence`; a **skill-log row** is written at merge and rolled up on the last Sunday of each month. Keep it append-only (e.g. `OpenSource/SKILL-LOG.md`) — one row per merged PR, no inflated claims. **Evidence rule:** no evidence → card stays out of `done`. Evidence = URL (issue/PR/merge) + date + exact command + short result (screenshots for UI, logs for tests). Never paste secrets or employer data into evidence.

| Date | Card | Repo | PR | Learned | What was hard | Tags |
|---|---|---|---|---|---|---|
| 2027-01-09 | oss-004 | owner/repo | #123 | Spring validation groups | Repro took 2 h; maintainer prefers parameterised tests | java, spring, test |

**Monthly review (20 min):** map rows to the stack lanes below. A lane with no row in 2 months is fine — pick one small `learning` or `test` card for it next sprint. Only after a **merged** PR should a skill appear on your resume/LinkedIn, phrased truthfully ("contributed a fix to …"), never as employer work and never with inflated metrics.

| Stack lane | Evidence that counts |
|---|---|
| Java / Spring Boot | bug fix, validation, JPA/SQL test, Spring module PR |
| TypeScript / React / Node | typed bug fix, component test, CLI/API change |
| Python | library fix, pytest coverage, API/bot PR |
| Observability | OTel/collector/agent config or instrumentation + tests |
| Kubernetes / Docker | manifest/Helm/controller fix, docs + CI evidence |
| Cloud / AWS / Azure Pipelines | provider/CDK/CLI fix, pipeline template with test |
| DB / SQL / CQRS | query/migration correctness, event-sourcing test, concurrency case |

## 12. First 30 days (22 Dec 2026 → 25 Jan 2027)

| Week | Dates | Goal | Exit criteria |
|---|---|---|---|
| **Week 0** | 22–28 Dec (holiday) | **Audit:** triage the 6 open PRs (mergeability, CI, review state); read one grow repo's CONTRIBUTING + licence + CLA; pick 1 primary + 1 backup | Every open PR has a next action; primary + backup chosen; board evidence filled |
| **Week 1** | 29 Dec–4 Jan | Revive the top 2 open PRs: rebase onto upstream, run narrow tests, respond to review / one status comment | 2 PRs rebased + tested; human comments posted |
| **Week 2** | 5–11 Jan | Land a revived PR (or close it cleanly); if none are revivable, start one small grow-repo issue | ≥1 maintainer response or merge; or grow-repo issue claimed |
| **Week 3** | 12–18 Jan | First grow-repo contribution: reproduce + plan + smallest change | Plan approved; branch ready; tests run |
| **Week 4** | 19–25 Jan | Open/land the grow-repo PR; start backup-repo scouting (read-only) | PR open or merged; 2–3 backup candidates `scouted`; retro + skill log |

**Realistic expectation:** the first PR may take **2–4 weeks** from claim to merge (maintainer latency, CI, CLA, review cycles). That is normal — don't open a second PR just to feel productive.

## 13. Weekly Sunday checklist (30 min)

- [ ] **5 min — Board audit:** every card's status matches reality; `pr_open` cards have the PR URL; move only evidence-backed cards.
- [ ] **5 min — Notifications:** review comments, CI failures, maintainer questions. Reply only where a human reply is due; no bump before ~7 days, one at ~2 weeks.
- [ ] **10 min — Plan the week:** pick **1** primary from `ready`; set `next_action`; check the calendar for a heavy office week → pre-declare zero-week if needed.
- [ ] **5 min — Groom:** run the Scout prompt (or review its weekend output); verify at most 1–2 new cards; delete dead leads; stay ≤2 WIP.
- [ ] **5 min — Sprint hygiene:** check sprint dates/goal; note the Saturday deep-work slot; confirm the backup repo is still the backup.

**Sprint planning with an agent — split of work**

- **Agent proposes:** reads `board.json`, flags stale cards and due follow-ups, ranks `ready`/`scouted`, drafts the sprint goal + 3 candidate `next_action`s, estimates size, suggests what to drop/park.
- **You decide:** the single primary, real hours available this week, whether to declare zero-week, whether a card meets DoR/ethics, and every message to a maintainer. The agent edits the board only after you approve.

```text
Planning prompt (Sunday): You are the Scrum-Master. Read OpenSource/CONTRIBUTION-OS.md and OpenSource/board.json.
Today is <date>; sprint <S1> is <start>–<end>; I realistically have <4–6> h this week and my office week is <normal/heavy>.
Do: (1) audit statuses vs evidence; (2) list stale/open PRs due a follow-up or park; (3) rank Ready cards and say which single one to make primary, with a one-line rationale; (4) propose the sprint goal and each card's next_action; (5) name cards to drop/park.
Output a short table + a JSON patch proposal. Do not edit board.json until I say "apply". Do not pick anything that fails DoR or the bank guardrails. I will pick the primary and approve.
```

## 14. Anti-patterns

| Anti-pattern | Why it hurts | Do instead |
|---|---|---|
| Issue squatting / claiming without starting | Blocks maintainers and other contributors; reputation hit | Claim only when the first block is scheduled within 48 h |
| Fixing 20 issues at once / 20 PRs in a week | Unreviewable, sloppy, looks like volume farming | 1 primary card, 1 small PR per sprint |
| Huge refactor PR ("while I was here…") | Rejected, wastes reviewer time, hides the real fix | Smallest diff for one issue; propose refactors in a separate issue |
| AI review spam / AI comments on others' PRs | Obvious noise, can violate CoC, burns goodwill | Human-written, specific comments only |
| Taking an assigned or already-PR'd issue | Duplicate work, conflict | Verify unassigned + no linked PR (Scout rule) |
| Arguing in reviews / pinging maintainers | Burns goodwill, gets you muted | One polite follow-up after ~2 weeks, then park |
| Leaking employer info / using office code | Conduct/policy breach, legal risk | Public, synthetic, personal-account only; re-read §8 |
| Chasing many repos at once | No context, shallow PRs | 1 primary ≥2 sprints; backup only scouted |
| Trusting the agent's test claim / letting OSS eat sleep | False evidence is the worst outcome; burnout risks the job | Human runs the commands and pastes real output; hard block stop; zero-week is legal |

*Last updated: 22 Dec 2026.*
