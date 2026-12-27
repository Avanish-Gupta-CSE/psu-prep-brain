# TS / React / Node scout — new projects with genuinely free issues

**Scouted:** 25 Dec 2026 (IST, ~21:06–21:20) by `scout-ts-node` · **For:** Avanish Kumar Gupta (UCO Bank DIT, Kolkata; ex-Berkadia React/Node/TS) · **Ask:** NEW TS/React/Node projects beyond the 22 Dec shortlist, with a **genuinely claimable** issue *today*.
**Companions:** [STACK-MATCH.md](../STACK-MATCH.md) (ClickStack #4027 / Ghost) · [PROJECT-SHORTLIST.md](../PROJECT-SHORTLIST.md) · [AVAILABILITY-CHECK.md](AVAILABILITY-CHECK.md).
**Snapshot, not a promise.** Every state below is 25 Dec 2026; re-run the claim check before commenting. `n/v` = not verified in this pass.

---

## Verdict first

Only **three** project+issue combos survived the strict check. None had two equally clean **fresh** issues — each has one (Bruno has an older second).

| # | Project | Free issue (25 Dec 2026) | Effort | One-line claim check | Why it fits |
|---|---|---|---|---|---|
| **1** | **[Kaneo](https://github.com/usekaneo/kaneo)** · MIT · 10.2k★ | **[#2423 — feat(web): support collapsing and expanding long task descriptions](https://github.com/usekaneo/kaneo/issues/2423)** · created 17 Dec 2026 · `priority:medium` `ready-for-contribution` `mellon: reviewed-unsure` | **S–M** | **OPEN · unassigned · 1 comment = `kaneo-mellon` bot only (no human claim) · no linked PR · no open PR mentions 2423** | React 19 + TS 7 web, Hono + Drizzle Node API, Postgres, pnpm, Docker, 25 GitHub workflows. **The only fresh issue with a maintainer `ready-for-contribution` label** — least ambiguous go-ahead. |
| **2** | **[Hoppscotch](https://github.com/hoppscotch/hoppscotch)** · MIT · 81.2k★ | **[#6949 — Team workspace: saving an open tab silently reverts a teammate's newer save](https://github.com/hoppscotch/hoppscotch/issues/6949)** · created 24 Dec 2026 · no labels | **M** | **OPEN · unassigned · 0 comments · no labels · no linked PR · no open PR mentions 6949** | TS 5.9 + NestJS 11 + Prisma 7 backend, pnpm, Docker. Real stale-tab conflict bug. **Caveat: frontend is Vue 3.5, not React.** |
| **3** | **[Bruno](https://github.com/usebruno/bruno)** · MIT · 49.0k★ | **[#10152 — ENOENT: no such file or directory (uploaded files lost after restart)](https://github.com/usebruno/bruno/issues/10152)** · created 8 Dec 2026 · `bug` `status-new` | **M** | **OPEN · unassigned · 0 comments · no linked PR · no open PR mentions 10152** | React 19 + TS + Electron + Node, npm workspaces, MIT. API-client domain (Postman-like) — close to your REST/API tooling. |

**Also clean but older / weaker (Bruno second issue):** [#9961 — Chunked `text/html` responses no longer render progressively; response pane waits for full body](https://github.com/usebruno/bruno/issues/9961) · created 24 Nov 2026 · no labels · **OPEN · unassigned · 0 comments · no linked PR · no open PR mentions 9961** (all-state search hit only unrelated closed #9670; timeline empty). Effort M–L. 31 days old and untriaged — only take if a maintainer blesses it.

**Biggest non-finding:** **Umami** (MIT, React/Next.js/TS, Prisma/Postgres, 41k★, pushed 24 Dec) looked like the richest pond — ten fresh 0-comment bugs — but the reporter(s) opened a PR minutes after filing nearly all of them. It is the day's clearest lesson in "unassigned ≠ free": **#5001 → PR #5002, #4998 → #5000, #4983 → #4984, #4958 → #4959, #4989 → #4990**; #5003 says *"I have a fix ready and will open a PR against dev shortly"*; #4986 ends *"I'm happy to open a PR against dev"*; #4966/#4954/#4942/#4940/#4936 are already labelled `fixed in dev`. **No Umami issue is free.**

> Note on novelty: **Kaneo and Bruno are new to the shortlist.** Hoppscotch was previously dismissed for "no usable open starter funnel"; re-checking today found fresh, unclaimed bugs (#6949, #6914, #6947 — only #6949 is clean). It is a re-verification, not a brand-new name.

---

## Assessed (12 projects)

| Project | Stack (evidence) | Size | Activity | Gates | Free issue (25 Dec) | Verdict |
|---|---|---|---|---|---|---|
| **Kaneo** | React 19.3.1, TS 7.0.2, Vite, TanStack Query; Hono 4.13, Drizzle 0.45, Node; Postgres; pnpm 12; `Dockerfile.kaneo`, `compose.yml` | 10.2k★ · MIT | pushed 24 Dec · 25 workflows (`ci.yml`, `contribution-eligibility.yml`, `docker.yml`, …) | **PR must link an open `ready-for-contribution` issue** unless vouched (met by #2423). `AI_POLICY.md`: AI for code/exploration OK; issue/PR prose in your own voice. `slop` bot label advisory. | **#2423** | **TOP 1 — go here** |
| **Hoppscotch** | TS 5.9.3, **Vue 3.5.41** (no React), NestJS 11.2.11, Prisma 7.10.1; pnpm 10.34.9; Docker compose | 81.2k★ · MIT | pushed 14 Dec | CONTRIBUTING (generic): discuss the change via an issue first; no CLA/DCO file or wording found. Untriaged bug → comment first. | **#6949** | **TOP 2 — TS/Node + Vue only** |
| **Bruno** | React 19.0.0, TS, Electron, Node; npm workspaces; `packages/bruno-app`, `bruno-electron`, `bruno-filestore` | 49.0k★ · MIT | pushed 24 Dec · 7 workflows | `contributing.md` (no CLA/DCO wording found). No starter label on the free bugs; both untriaged → ask first. | **#10152** (+ older #9961) | **TOP 3 — react/electron** |
| **Umami** | Next.js/React/TS, Prisma/Postgres, Node | 41.0k★ · MIT | pushed 24 Dec | CONTRIBUTING: target `dev` (not `master`), `pnpm build` + `pnpm lint`, no CLA | **none** — see race above | **REJECT today** |
| **Actual Budget** | TS/React web + React Native mobile, Node sync server, SQLite, Yarn | 31.0k★ · MIT | pushed 25 Dec | AI usage policy linked in CONTRIBUTING; `help wanted` label | none: **#10042→PR #10073**, **#10047→#10081**, **#10049→#10076**; #10041 tied to merged #9985 | **WATCH** — all fresh `help wanted` mobile bugs taken in ~2 days |
| **Postiz** | Next.js/React, NestJS/Node, Prisma/Postgres, Docker | 44.5k★ · **AGPL-3.0** | pushed 23 Dec | **CLA required** (ICLA/CCLA) + *"we do not accept Pull Requests generated primarily by AI tools"* | fresh 0-comment bugs exist (#2584, #2581, #2579, #2580, #2582) but the gate is the issue | **REJECT for now** — AGPL + CLA + AI policy |
| **Formbricks** | Next.js/React/TS, Prisma/Postgres | 13.4k★ · licence "Other" (`n/v`) | pushed 25 Dec | no CLA found in CONTRIBUTING; `bug` triage | none: **#10351 already fixed in PR #10457**; **#10289 "engineering team picked this up"** | WATCH |
| **Documenso** | Next.js/React/TS, Prisma/Node | 16.2k★ · AGPL-3.0 | pushed 24 Dec | **CONTRIBUTING banner: "We are no longer accepting external pull requests."** | n/a | **REJECT** (paused external PRs) |
| **Supabase (Studio / platform)** | Studio: Next.js/React/TS; repo also ships Go CLI | 116k★ · Apache-2.0 | pushed 25 Dec | huge triage; `external-issue`/`pr-opened` labels | **#55272→PR #55277**; #55692's root cause is in `supabase/cli` **Go** config | REJECT (taken / Go) |
| **Novu** | React dashboard, NestJS/Node, TS, Mongo/DocumentDB | 40.5k★ · licence "Other" (`n/v`) | pushed 24 Dec | **"pull requests in this repository are limited to collaborators"** (comment on #13923) | #13923: reporter posted a fork compare; #13910 claimed in comment | **REJECT** — contribution gate |
| **NocoDB** | Vue/Nuxt + Node (NestJS) TS; SQL | 65.8k★ · licence "Other" (`n/v`) | pushed 23 Dec | AGPL-family historically — verify; Vue, not React | #15370 is a garbled duplicate report (0 comments, no PR) — unusable spec | PASS |
| **OpenCut** | Next.js/React/TS, Node | 101k★ · MIT | **last push 24 Sep 2026** (3 months) | n/v | n/v | WATCH — stale |

**Also checked, no fit:** **Appsmith** — Apache-2.0, React/TS frontend + **Java** backend; strict `Good First Issue` + `no:assignee -linked:pr` query returned **0**; fresh #42788 and #42764 both claimed in comments. **Medusa** — every fresh bug carries `requires-team`; MikroORM. **Langfuse / Twenty / Docmost / Outline / Plane / Cal.com** — already on the 22 Dec shortlist/watch list; not re-scored here.

---

## Top 3 in detail

### 1. Kaneo — #2423 (best bet)

**Issue:** [usekaneo/kaneo#2423](https://github.com/usekaneo/kaneo/issues/2423) — *feat(web): support collapsing and expanding long task descriptions* · created **17 Dec 2026** · `priority:medium`, `ready-for-contribution`, `mellon: reviewed-unsure`.
**Claim check, 25 Dec 2026:** `gh issue view 2423 -R usekaneo/kaneo` → `state: OPEN`, `assignees: []`, labels above, **1 comment = `kaneo-mellon` AI-review bot only** (a boilerplate AI-policy notice, not a person), body has no "I'll take it" and no PR link. `gh pr list -R usekaneo/kaneo --state open --search 2423` → **0**; `--state all --search 2423` → only old, unrelated closed/merged PRs (#1491, #1433, #1639, #1417, #621); issue timeline has no cross-references. **No open PR mentions 2423; no linked PR.**
**Why fit:** the label is maintainer-applied and is *the* ticket into a PR for an unvouched contributor (see CONTRIBUTING "Contribution eligibility": PR must `Fixes #` an open `ready-for-contribution` issue, else it is auto-converted to draft). React 19 + TS + TanStack Query, Node/Hono/Drizzle, Postgres, Docker, MIT.

**What to change (where):**
- `apps/web/src/components/task/task-description.tsx` — the read-only description renderer (tests next to it in `task-description.test.tsx`). Wrap long content (suggest ~250–300 px / ~10–12 lines) in a collapsible container with gradient fade; add **"Show more" / "Collapse"** controls.
- `apps/web/src/components/task/task-description-editor.tsx` — keep entry into edit mode seamless (expanded, no scroll jump, no content loss). `task-details-content.tsx` composes the detail view; `task-details-sheet.tsx` (and the public `public-project/task-detail-modal.tsx`) share the surface — check both.
- Add tests: collapsed by default above threshold, expand/collapse toggles, short descriptions never collapse, edit mode opens full text, keyboard-accessible button, `aria-expanded`. Reuse existing test patterns.
- i18n: strings live in locale files — check how `task-description.tsx` gets labels (n/v exact keys).

**Setup/test:** per `ENVIRONMENT_SETUP.md` — **Node 24.15+ in the 24.x line or Node 26+, pnpm 12, local PostgreSQL** (Redis + object storage optional); `pnpm install` → `pnpm dev` (starts only API + web). Root scripts: `pnpm test`, `pnpm typecheck`, `pnpm lint` (`vp check`). `compose.local.yml` / `compose.yml` + `Dockerfile.kaneo` exist for Docker. Exact commands not run here (read-only pass).
**Gates/risks:** ✅ label already present; AI code allowed but write the comment and PR prose in **your own words** (a bot comments on AI-sounding text; an advisory `slop` label may appear). ⚠️ This is a **feature**, scope is prose not a spec — a maintainer may have UI opinions (threshold, where "Show more" sits); state a concrete plan in the issue first. `mellon: reviewed-unsure` just flags the AI review's confidence. Fresh (8 days) and only the bot has commented — move fast.

---

### 2. Hoppscotch — #6949

**Issue:** [hoppscotch/hoppscotch#6949](https://github.com/hoppscotch/hoppscotch/issues/6949) — *Team workspace: saving an open tab silently reverts a teammate's newer save* · created **24 Dec 2026** · no labels · no assignee.
**Claim check, 25 Dec 2026:** `gh issue view 6949` → `state: OPEN`, `assignees: []`, `comments: []`, body ends with an automated-test-run note (no claim, no PR link). `gh pr list --state open --search 6949` → **0**; `--state all --search 6949` → **0**; timeline has no cross-references; the reporter's only open PR is unrelated (#6906, starred requests). **No open PR mentions 6949; no linked PR.**
**Why fit:** TS 5.9, NestJS 11 + Prisma 7/Postgres backend, pnpm, Docker, MIT; collaboration/realtime sync bug — the kind of full-stack concurrency problem you'd want on a CV. **Not React:** the web client is Vue 3.5.41 (`packages/hoppscotch-common/package.json`). Good if TS/Node is the priority; skip if React hands-on is non-negotiable.

**What to change (where):** the open request tab does not subscribe to remote updates although the collection tree does. Start from:
- `packages/hoppscotch-common/src/helpers/teams/TeamRequest.ts` and the GraphQL subscription `packages/hoppscotch-common/src/helpers/backend/gql/subscriptions/TeamRequestUpdated.graphql` (there are sibling `TeamRequestAdded/Moved/Deleted` subscriptions) — see how the team collection tree wires its subscription and replicate for the active request tab.
- `packages/hoppscotch-common/src/components/...` REST team-request tab component (n/v exact name) — when an update event arrives: reload if the tab has no unsaved edits; if it has edits, show "request changed on server" and block/confirm the save instead of silent overwrite.
- Backend `packages/hoppscotch-backend/src/team-request/team-request.service.ts` + `team-request.resolver.ts` if the clean fix is an optimistic-concurrency check (e.g. reject an update with a stale `updatedOn`/revision). Decide with maintainers: UI-only warning vs server-side conflict rejection — server-side is the robust one.
**Setup/test:** pnpm 10.34.9; `pnpm install`; root scripts `pnpm dev` (`pnpm -r do-dev`), `pnpm test`, `pnpm lint`, `pnpm typecheck`; Docker compose files present. Node version and exact two-user repro harness n/v (issue gives the 2-browser steps; `127.0.0.1:9099/beta/req`).
**Gates/risks:** no CLA/DCO found; CONTRIBUTING is generic (discuss via an issue first — this issue exists). Untriaged/unlabelled: **comment your plan and ask before coding**. Design is open (realtime push vs version check); touches sync between tabs — keep the diff small and include a regression test at the store/service level if one exists. No comments yet, so you're early — but reporters here file fast; re-check on the day.

---

### 3. Bruno — #10152 (+ older #9961)

**Issue:** [usebruno/bruno#10152](https://github.com/usebruno/bruno/issues/10152) — *ENOENT: no such file or directory — uploaded files to a request resolve to the wrong path after app restart* · created **8 Dec 2026** · `bug`, `status-new` (author: Jeferson-Emanuel; Win 11, Bruno 4.4.0).
**Claim check, 25 Dec 2026:** `gh issue view 10152` → `state: OPEN`, `assignees: []`, **0 comments**, body has no claim / PR link. `gh pr list --state open --search 10152` → **0**; `--state all --search 10152` → **0**; timeline no cross-references; reporter has no open PRs. **No open PR mentions 10152; no linked PR.**
**Why fit:** React 19.0.0 + TS + Electron + Node, npm workspaces, MIT, 49k★, pushed 24 Dec; API client = your REST/Postman mental model. A real React/Node bug with a clear user story.
**What to change (where):** uploaded file bodies are lost because the stored path is resolved from the wrong base after restart. Inspect:
- `packages/bruno-app/src/components/RequestPane/FileBody/index.js` and `.../MultipartFormParams/index.js` (where a selected file is held / previewed), `packages/bruno-app/src/components/MultipartFileChipsCell/index.js`;
- `packages/bruno-filestore/src/formats/bru/utils/request-parse-and-redact-body-data.ts` + `formats/yml/common/body.ts` for how the file path is serialised; `packages/bruno-electron` for the request send path;
- Fix direction: persist the selected file path relative to the collection root (or keep an absolute path that survives restart) at selection time, and resolve it against the collection root when sending — and never silently send a broken path. Add a regression test around the serialise → reload → resolve round trip.
**Setup/test:** npm workspaces; `npm install`; root `npm run dev` → `node ./scripts/dev.js` (Electron with hot-reload); lint via `npm run lint`; CI has `tests-linux/macos/windows.yml`. Node version n/v. `contributing.md` at root.
**Gates/risks:** no CLA/DCO wording found in `contributing.md`; **untriaged (`status-new`), no maintainer response for 17 days** — ask first, and be ready to supply a minimal collection + upload repro (the issue has none). Repro is Windows-specific in the report (paths) but likely platform-independent — verify on your machine.
**Second (older) free issue:** [#9961](https://github.com/usebruno/bruno/issues/9961) — chunked `text/html` responses only render after the full body arrives (regression from streaming behaviour); 0 comments, no PR, no labels, 24 Nov 2026. Effort M–L; likely in the Electron/network response path + response pane rendering. Scope is fuzzier — treat as a follow-up conversation, not a starter.

---

## Rejected / watch list (same-day evidence)

**Caught by PR-text / timeline search (looked free: 0 comments, unassigned, no linked PR shown on list page):**
- **Umami** — #5001 closed by PR **#5002** (opened 3 s after the issue), #4998→**#5000**, #4983→**#4984**, #4958→**#4959**, #4989→**#4990**; #5003 self-claimed; #4986 author offers PR. Do not pick Umami from raw issue lists — the reporter files the PR in the same minute.
- **Kaneo** — #2417: maintainer said go ahead 24 Dec, claimant replied *"I created PR"* (PR not yet linked as I checked); #2407: claimed 15 Dec, maintainer approved 24 Dec; #2418: author *"I have a small fix ready"* + maintainer *"please send your fix"*; #2424: *"I will be working on this issue"* (25 Dec). Only #2423 is free.
- **Hoppscotch** — #6950→PR **#6952**; #6945→**#6946**; #6956→**#6957**; #6947: author linked a patch commit and *"I'll open the PR once my current one is resolved"*; #6914: *"If this sounds good, I'm happy to open a PR"*; #6908: comment claim + PR **#6915**.
- **Bruno** — #10300→PR **#10323** (cross-referenced, 18 Dec); #10167→PR **#10168**; #10205: maintainer could not reproduce (more info needed). Only #10152 and #9961 are clean.
- **Actual Budget** — #10042→**#10073**, #10047→**#10081**, #10049→**#10076**; fresh `help wanted` TestFlight bugs absorbed within ~2 days; mobile-only.
- **Supabase** — #55272→**#55277**; #55692 has no PR and 0 comments, but its root cause is in `supabase/cli` **Go** config (`s.Enabled = remoteConfig.SmtpHost != nil`) → outside TS/React/Node lane.
- **Formbricks** — #10351 was **already shipped** in PR #10457; #10289 maintainer: *"engineering team picked this up"*.
- **Novu** — #13923: *"pull requests in this repository are limited to collaborators"*, reporter posted a fork compare; #13910 claimed in comment with fork compare; #13811 ongoing design discussion. Not a claimable PR surface.
- **NocoDB** — #15370 is a garbled, duplicated report with no usable repro; no PR. Not worth a claim; Vue frontend, licence "Other" (check before any work).
- **OpenCut** — MIT but no push since 24 Sep 2026 → stale, watch.
- **Appsmith** — `Good First Issue` + strict filter → 0; #42788 and #42764 claimed in comments; React frontend but Java backend.
- **Medusa** — all fresh bugs `requires-team` (not for external claim).
- **Postiz** — 0-comment fresh bugs are real but blocked by AGPL-3.0 + CLA + no-AI-generated-PRs rule; not a good bank-employee first choice.
- **Documenso** — external PRs paused.
- **Langfuse** — fresh issues staff-owned (prior pass); **Twenty / Docmost / Outline / Plane / Cal.com** — already shortlisted/watch, no clean issue claimed here. **Hoppscotch #6949** is the only reconsidered watch-list name.

---

## Best place to start

1. **Kaneo #2423 — today.** It is the only candidate that is simultaneously fresh (17 Dec), maintainer-labelled `ready-for-contribution`, unassigned, human-comment-free, and PR-free. Read `apps/web/src/components/task/task-description.tsx` + its test, post a 3-line plan **in your own words** on the issue (AI policy), then ship `Fixes #2423` against `main`. Run `pnpm lint typecheck test` for touched packages.
2. Keep **Hoppscotch #6949** and **Bruno #10152** as the next two comments to post (both untriaged — ask first). They are also good "second lane" options: Hoppscotch if Node/NestJS + realtime sync is the goal (accept Vue); Bruno if React/Electron is the goal.
3. Re-run the strict filter on **Umami** only to confirm it is still PR-race; treat it as a watch (fast-moving reporter). Watch **Actual Budget** for non-mobile `help wanted` and **OpenCut** for activity.
4. Do **not** start Postiz (AGPL/CLA/AI), Documenso (paused), Novu (collaborators only), or any Umami fresh issue.

**Re-run (≈2 min per repo):**
```bash
gh issue list -R OWNER/REPO --state open --search "no:assignee -linked:pr sort:created-desc" \
  --json number,title,createdAt,labels,comments,url
gh issue view N -R OWNER/REPO --json state,assignees,labels,comments,body
gh pr list -R OWNER/REPO --state all --search "N" --json number,state,title,createdAt
gh api repos/OWNER/REPO/issues/N/timeline --jq '.[] | select(.event=="cross-referenced" or .event=="connected")'
```
Reject if the thread has any "I'll take this / fix ready" comment, if a PR mentions N (any state, recent), or if the issue needs a gate you don't meet (CLA/AI/ready-for-contribution/collaborators-only).

---

*Written 25 Dec 2026 by `scout-ts-node`. Read-only: no clones, comments, claims, or pushes. All issue/PR states from the GitHub API at ~21:06–21:20 IST; timestamps UTC as returned. Stars and push dates from `gh api repos/...`; stack versions from `package.json` via the GitHub contents API. Licences marked "Other"/"n/v" were not resolved to an SPDX id in this pass — verify before contributing. Not legal advice for a bank employee.*
