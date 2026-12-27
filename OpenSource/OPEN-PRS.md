# Existing OSS footprint & open-PR revive list

**Audited:** 22 Dec 2026 (Asia/Kolkata) · Source: GitHub search + public PR pages/API.
**Why this matters:** you are not starting from zero. You already have merged work in **Checkstyle** and **Joplin**, plus **6 open external PRs** from Jan–Mar 2026. Finishing those is the fastest way to get a visible win and a maintainer review — before starting anything new.

## 1. Snapshot (public GitHub, 22 Dec 2026)

| Metric | Count |
|---|---|
| PRs authored (all repos, incl. own) | 50 |
| PRs merged (all repos) | 28 |
| External merges | **4** — Checkstyle ×3, Joplin ×1 |
| External PRs currently open | **6** — Rocket.Chat ×4, JSON Schema ×2 |
| Own-repo merged PRs | 24 (22 in `digital-eoi-module`) |
| Last external merge | **16 Mar 2026** (Joplin #14752) — 9 months ago |

### Merged external contributions (proof of ability)

| Repo | PR | What it did | Merged |
|---|---|---|---|
| checkstyle/checkstyle | [#19231](https://github.com/checkstyle/checkstyle/pull/19231) | Issue #19064: add third test to XpathRegressionNestedTryDepthTest | 15 Mar 2026 |
| checkstyle/checkstyle | [#18780](https://github.com/checkstyle/checkstyle/pull/18780) | Issue #15456: define violation messages for NestedTryDepthCheck | 28 Jan 2026 |
| checkstyle/checkstyle | [#18765](https://github.com/checkstyle/checkstyle/pull/18765) | Issue #17882: update JAVADOC_INLINE_TAG_END of JavadocCommentsTokenTypes to new AST format | 27 Jan 2026 |
| laurent22/joplin | [#14752](https://github.com/laurent22/joplin/pull/14752) | Desktop: wrap hardcoded strings in MasterPasswordDialog with `_()` for i18n | 16 Mar 2026 |

**Read:** these four repos already know your name/work. Checkstyle and Joplin are warm, lower-friction places to continue. Rocket.Chat and JSON Schema have your open PRs and context.

---

## 2. Six open external PRs — state and next action

All six were opened **Jan–Mar 2026** and are now ~9–11 months old. Neither has a human maintainer approval yet. Treat them as a **revive queue**, not as "waiting". Before doing anything: re-read the PR, check mergeability/CI on GitHub, then decide rebase / fix / bump / close.

| # | PR | Stack / surface | State on 22 Dec 2026 | Last human activity | Next action |
|---|---|---|---|---|---|
| 1 | [RocketChat/Rocket.Chat #39642](https://github.com/RocketChat/Rocket.Chat/pull/39642) | TS/React · `SectionBlock` UI kit | OPEN · 1 commit · 2 files · +7/−2 · mergeability *unknown* · only bot comments | none — bots only (Mar 15) | Easiest diff to revive: check mergeability, rebase on `develop`, run the package tests; then one concise status comment. |
| 2 | [RocketChat/Rocket.Chat #39644](https://github.com/RocketChat/Rocket.Chat/pull/39644) | TS/React · Navbar search hook | OPEN · 1 commit · 2 files · +9/−1 · mergeability *unknown* · only bots | none — bots only (Mar 15) | Same as above: rebase + verify Escape-key behaviour still reproduces on current `develop`. |
| 3 | [RocketChat/Rocket.Chat #39641](https://github.com/RocketChat/Rocket.Chat/pull/39641) | TS types · moderation API | OPEN · 1 commit · 4 files · +9/−52 · mergeability *unknown* · only bots | none — bots only (Mar 15) | Check whether the type change still fits the current moderation API; rebase + typecheck/test. |
| 4 | [RocketChat/Rocket.Chat #39643](https://github.com/RocketChat/Rocket.Chat/pull/39643) | TS/React · admin tables error states | OPEN · 2 commits · 3 files · +30/−6 · 1 inline bot review comment, **addressed by you** · CLAassistant says all committers signed (2 Dec 2026) | your reply Mar 15; CLA prompt Dec 2 | Closest to merge-ready: verify the addressed comment is resolved, check mergeability/CI, rebase, one polite bump asking for a maintainer look. |
| 5 | [json-schema-org/tour #210](https://github.com/json-schema-org/tour/pull/210) | TS/MDX · docs lesson (`unevaluatedItems`) | OPEN · 2 commits · 2 files · +134 · **mergeable: clean** · reviewer jdesrosiers commented; feedback addressed; reviewer said wording "looks better" and left the rest to maintainers | your bump Mar 15 | No code block: one final concise nudge in the PR (or a maintainer ping per CONTRIBUTING) — if silent, park it; it's clean and ready for maintainers. |
| 6 | [json-schema-org/website #2171](https://github.com/json-schema-org/website/pull/2171) | TS/web · feedback form validation | OPEN · 1 commit · 2 files · +76/−3 · no human review · bot template check "missing kind of change description" (Jan 27) · mergeability *unknown* | your bump Mar 15 | Fix the PR description/kind-of-change field, rebase, check the preview/tests; then one polite bump. |

**Notes on evidence:** counts and status are from the public PR objects on 22 Dec 2026; "mergeability: unknown" is what GitHub returned for those PRs at audit time — verify on the PR page before rebasing. CLAassistant's signed comment is visible on #39643; verify the CLA check for the other three Rocket.Chat PRs before asking for review.

---

## 3. Recommended revive order (1 block each, ~45 min)

1. **Rocket.Chat #39643** — closest to done; has been reviewed and CLA is confirmed. Get a maintainer response.
2. **Rocket.Chat #39642 → #39644 → #39641** — one small PR at a time; rebase branch, run the narrow tests, then a single status comment on each.
3. **JSON Schema tour #210** — mergeable clean, reviewer-approved wording; one nudge only.
4. **JSON Schema website #2171** — fix the template/kind-of-change issue, rebase, nudge.
5. If a maintainer says "no longer relevant" / no response after a final nudge → **close politely or park** (`P2`, note it) and move to the next repo. Do not keep pinging.

**Revive checklist (per PR):**

- [ ] Read the full PR + all comments; list every open question/requested change.
- [ ] Check CI and mergeability on GitHub (or `gh pr view <n> --repo <repo> --json mergeable,mergeStateStatus,statusCheckRollup`).
- [ ] Fetch upstream; rebase the branch onto the current default branch (`develop` for Rocket.Chat, `main` for JSON Schema); resolve conflicts keeping the smallest fix.
- [ ] Run the repo's narrow tests/lint/typecheck for the touched package; record exact commands + output.
- [ ] Re-read the diff against the issue; self-review before writing anything.
- [ ] Post **one** concise, human-written comment: what you updated, CI/test result, question for the reviewer. Keep it short; no "any update?" spam.
- [ ] Wait ~7–14 days. One follow-up max.

**Sprint-1 outcome that counts:** ≥1 existing PR gets a maintainer response or merge. If a PR is rejected, close it gracefully and record what you learned.

---

## 4. What this means for project choice

| Lane | Repo | Why it's yours | Role |
|---|---|---|---|
| **Warm TS/React** | **Rocket.Chat** | 4 open PRs, TS/React, huge active product | Revive lane — primary for Sprint 1 |
| **Warm Java** | **Checkstyle** | 3 merged PRs, fast review culture, Java/static analysis | Default Java home for a 1–2 h win |
| **Warm TS/docs** | **Joplin / JSON Schema** | 1 merged Joplin PR; 2 JSON Schema PRs in flight | Small low-friction contributions |
| **New grow lane** | e.g. OpenTelemetry / Apache Fineract / Testcontainers | Fits observability, banking domain, Docker | Pick **one** from `PROJECT-SHORTLIST.md` after the revive queue is handled |

Do **not** add more open PRs / more repos until the six above are resolved (merged, closed, or parked). New repo exploration in Sprint 1 is read-only scouting only.

*Last updated: 22 Dec 2026.*
