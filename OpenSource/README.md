# Open Source Contribution — hub

> **Claim-check correction (25 Dec 2026, 21:05 IST):** the "free" issues **Moto #10710**, **Spring Modulith #1048**, and **Ghost #33737** are now covered by open PRs — **#10497**, **#1641**, **#33815** respectively (the PRs mention the issue numbers in title/body; GitHub's "linked PR" UI did not show them). Do **not** take them. The earlier "clean" references below are historical. New scouts are finding replacement issues now.



**Created 22 Dec 2026** · for Avanish (UCO Bank DIT, Kolkata · ex-Berkadia) · ~4–6 focused h/week · 2-week sprints · **revive-first**, then one grow lane.

> **If you read one thing:** [SPRINT-01.md](SPRINT-01.md) → open the [board](../docs/opensource/index.html) → read [PROJECT-SHORTLIST.md](PROJECT-SHORTLIST.md) §2.

> **New (25 Dec 2026) — stack-matched pick for TS + React + Node + SQL + Docker + logs + CI/CD + cloud:** [STACK-MATCH.md](STACK-MATCH.md) → **ClickStack** (logs-first: TypeScript, React 19, Node/Express, ClickHouse SQL, Docker, 20 workflows, ClickHouse Cloud; free [#4027](https://github.com/ClickHouse/ClickStack/issues/4027) fixed in open [PR #4028](https://github.com/ClickHouse/ClickStack/pull/4028)) or **Ghost** (Knex-exact + AWS S3; free [#33737](https://github.com/TryGhost/Ghost/issues/33737)). Board cards `oss-030`–`oss-033`.

---

## What the audit found (22 Dec 2026)

| | |
|---|---|
| PRs authored (all repos) | **50** |
| Merged (all repos) | **28** |
| **External merges** | **4** — Checkstyle ×3 (#18765, #18780, #19231), Joplin ×1 (#14752) |
| **Open external PRs** | **6** — Rocket.Chat #39641–#39644 (4), JSON Schema tour #210, website #2171 |
| Last external merge | **16 Mar 2026** — 9 months ago |

**Diagnosis:** this is not a "find a first project" problem. You have proven merged work, four merged-PR repos' worth of context, and six PRs still waiting. The highest-leverage move is to **revive the open queue** and rebuild a small weekly rhythm — then add **one** new repo whose starter funnel is actually live. Details: [OPEN-PRS.md](OPEN-PRS.md).

---

## The plan in three moves

```
S0  22–28 Dec   Audit 6 open PRs + pick 1 grow lane + 1 backup + verify ONE free issue
S1  29 Dec–11 Jan  Land ≥1 revived PR + claim the clean grow-lane issue
S2  12–25 Jan   First grow-lane PR + one backup contribution + retro
```

- **Starter-issue reality check (second pass):** `open + unassigned` is **not** `free`. Most labelled "good first issues" are already claimed by linked PRs or commenters — Testcontainers #8797 has 5 linked PRs; Backstage #35281 has one; Checkstyle #21417 has a merged linked PR + dozens of file claims. Evidence: [research/AVAILABILITY-CHECK.md](research/AVAILABILITY-CHECK.md).
- **Cleanest new-repo lead today:** **Moto #10710** (Python/AWS; open, unassigned, **0 comments**, fresh 11 Dec 2026). **Java/Spring clean lead:** **Spring Modulith #1048** (maintainer-welcomed). **Join a slice:** Argo Workflows #13610. **Propose:** Airflow #21900/#46293. Checkstyle warm lane: scan `approved` + comments — not #21417.
- **Best-fit project-first picks (watch for fresh issues):** Testcontainers Java, Backstage, Micrometer, OpenSearch, Keycloak — and the long game Apache Fineract.
- **Do not start:** LocalStack (archived 23 Mar 2026), the already-claimed GFI links, or any extra repo until the 6 open PRs are resolved.

Full reasoning + links: [PROJECT-SHORTLIST.md](PROJECT-SHORTLIST.md). Raw evidence: [`research/`](research/).

---

## Open the board

- **Hosted (after pushing `main`):** https://avanish-gupta-cse.github.io/psu-prep-brain/opensource/ — GitHub Pages publishes `docs/`, same as the exam tracker.
- **Local:** open `docs/opensource/index.html` in a browser (works from `file://`; no server, no CDN, no fetch).
- **State:** board cards live in `OpenSource/board.json`, inlined into the page by `OpenSource/build_board.py`. Your working state is in this browser's `localStorage`.
- **Sync across devices / commit progress:** in the page → **Export JSON** → save it as `OpenSource/board.json` → `python3 OpenSource/build_board.py` → commit & push. **Import JSON** merges by card id (it never deletes cards missing from the file).
- **Why a separate board?** Your GitHub Project board (GitHub Issues via `scripts/board.sh`) stays for the work project; this is a personal, private-to-you board for OSS growth and doesn't touch that repo. `gh` auth was invalid during the audit — re-run `gh auth login` for CLI work.

---

## Files

| File | What it is |
|---|---|
| **[CLICKSTACK-4027.md](CLICKSTACK-4027.md)** | Local contribution packet: root cause, commit `eae6687`, verification, claim comment + PR draft for #4027 |
| **[STACK-MATCH.md](STACK-MATCH.md)** · [visual page](stack-match.html) | 25 Dec stack-match decision: ClickStack (logs-first) vs Ghost (Knex-exact) + verified-free issues and gates |
| **[SPRINT-01.md](SPRINT-01.md)** | S0 + S1 calendar (22 Dec–11 Jan), block-by-block, rebase recipe, comment templates |
| **[PROJECT-SHORTLIST.md](PROJECT-SHORTLIST.md)** | Ranked shortlist: warm base, 5 grow-lane candidates, lane map, watchlist, don'ts, domain bets |
| **[OPEN-PRS.md](OPEN-PRS.md)** | Your GitHub footprint + the 6-PR revive queue + per-PR next action |
| **[CONTRIBUTION-OS.md](CONTRIBUTION-OS.md)** | The operating manual: cadence, board columns, DoR/DoD, agent roles + prompts, guardrails, licence/CLA, skill log |
| **[SKILL-LOG.md](SKILL-LOG.md)** | Append-only evidence log (backfilled with your 4 merged PRs) + monthly lane review |
| **[board.json](board.json)** | Source of truth for the scrum board (33 cards: S0, S1, S2, backlog) |
| **[build_board.py](build_board.py)** | Re-inlines `board.json` into `docs/opensource/index.html` |
| **[docs/opensource/index.html](../docs/opensource/index.html)** | Visual Kanban: sprint filter, search, drag/◀▶, edit dialog, blocked flag, export/import |
| **[research/](research/)** | Raw evidence: [jvm-banking.md](research/jvm-banking.md), [js-node.md](research/js-node.md), [python-cloud.md](research/python-cloud.md), and the claim-check [AVAILABILITY-CHECK.md](research/AVAILABILITY-CHECK.md) |
| Agent definitions | [oss-scout](../.github/agents/oss-scout.agent.md), [oss-implementer](../.github/agents/oss-implementer.agent.md), [oss-reviewer](../.github/agents/oss-reviewer.agent.md) |

---

## Using your agents

**Chain:** Scout (read-only candidates) → **you** triage/claim → Implementer (reproduce → plan → **STOP for your APPROVED** → smallest change + tests) → Reviewer (read-only verdict + PR text) → **you** read diff + run tests + open PR → **you** reply to review. Chronicler (chat prompt) for sprint retro / board patches.
Agent files: `.github/agents/oss-*.agent.md`; copy-paste prompts are in [CONTRIBUTION-OS.md](CONTRIBUTION-OS.md) §6.

**Human-only gates (never delegate):** pick the issue; post every comment/claim/PR; approve the plan; read the diff and run tests; sign DCO/CLA; decide ship/fix/park. Agents never get your GitHub token and never push/post.

**Guardrails in one line:** public repos + synthetic data only; never use UCO Bank code/data/credentials/internal docs, office devices or office network; personal identity and time; no AI spam or unverified test claims; check licence/CLA/AI policy; small PRs, one issue each.

---

## Assumptions & notes (22 Dec 2026)

- `.brain/` still reflects **18 Sept 2026 exam mode** (HAL/IOCL). I did not rewrite exam priorities; the OSS track has its own brain note: [`.brain/OpenSource.md`](../.brain/OpenSource.md). If exam plans/outcomes changed, update them separately.
- Issue counts/labels/assignees are snapshots from 22 Dec 2026 (three research agents + lead). Re-check before claiming. Some `n/v` items in `research/` were not verified because the unauthenticated GitHub API budget ran out.
- **Second-pass correction:** the first research pass counted open GFIs; the lead then re-opened the top issues and found most already claimed via linked PRs or comments. `research/AVAILABILITY-CHECK.md` records what is actually free; `BOARD` cards marked "claimed" are backlog-only, not recommendations.
- Effort S/M/L is an estimate unless the repo has an effort label. `updated_at` can be a bot bump.
- The shortlist is a snapshot of the ecosystem — re-run the Scout prompt weekly (see `PROJECT-SHORTLIST.md` §7) rather than re-reading this whole folder every sprint.

*Last updated: 22 Dec 2026.*
