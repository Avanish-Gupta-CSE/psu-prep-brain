# Stack-match pick — 25 Dec 2026

> **Claim-check correction (25 Dec 2026, 21:05 IST):** the "free" issues **Moto #10710**, **Spring Modulith #1048**, and **Ghost #33737** are now covered by open PRs — **#10497**, **#1641**, **#33815** respectively (the PRs mention the issue numbers in title/body; GitHub's "linked PR" UI did not show them). Do **not** take them. The earlier "clean" references below are historical. New scouts are finding replacement issues now.



**Visual one-pager:** [stack-match.html](stack-match.html) · **The ask:** a project that uses **TypeScript, React, Node.js, SQL (Knex-like), Docker, a log-watching tool, CI/CD, AWS/any cloud** — and where we can *actually start contributing*.
**Method:** two parallel research agents + lead check (this file is the decision; raw evidence: [apps](research/stack-match-apps.md) · [observability](research/stack-match-observability.md)). Every recommended issue below was checked **25 Dec 2026**: `OPEN` · `assignedActors: []` · no linked PR (open or closed) · **0 comments** · no claim.

## Verdict

**Start with [ClickHouse/ClickStack](https://github.com/ClickHouse/ClickStack)** — the repo formerly called HyperDX. It is the closest overall match: a logs-first observability product built on **TypeScript + React 19 + Node/Express + ClickHouse SQL + Docker + GitHub Actions + ClickHouse Cloud**. One fresh, genuinely unclaimed bug is available right now: #4027. (#4016 also shows zero comments, but its reporter ended the issue with "I'd like to work on this" — treat it as claimed and leave it.) **Only gap:** SQL is **ClickHouse SQL** (not Knex), and the cloud is ClickHouse Cloud (no AWS SDK).

**If Knex specifically is the point → [Ghost](https://github.com/TryGhost/Ghost)** is the Knex-exact alternative with free issues: **Knex + React 18 admin + Node/Express + TypeScript + Docker + GitHub Actions + AWS S3**, MIT. (Backstage has the same core stack but no clean code starter today.) Ghost has one clean config bug (#33737) and one SQL-leak report (#34335 — security-adjacent, ask the maintainers first). **Trade-off:** no log-viewer UI (structured logs + Sentry only) and a broad contributor-licence grant clause.

| Requirement | ClickStack | Ghost |
|---|---|---|
| TypeScript | ✅ `^6.0.3` (api + app) | ✅ 1,227 `.ts` files in `ghost/core`; admin TS |
| React | ✅ React 19.2.3 · Next 16.4.5 | ✅ React 18 admin (`clients/admin`) |
| Node server | ✅ Express 4.19 + Next API · Node ≥22.16 | ✅ Express · Node 26.15.1 |
| SQL like Knex | ✅ **ClickHouse SQL** (raw SQL charts, SQL editor); no Knex | ✅ **Knex** + `knex-migrator` + MySQL/SQLite |
| Docker | ✅ compose + `docker/hyperdx/Dockerfile` | ✅ `Dockerfile.production` + Docker dev |
| Watch logs | ✅ **the product**: OTel logs/traces/metrics + replay | ◐ `@tryghost/logging` + Sentry; no log UI |
| CI/CD | ✅ 20 GitHub Actions workflows | ✅ 28 workflows incl. `ci.yml`, `e2e-tests.yml` |
| AWS / cloud | ◐ ClickHouse Cloud (no AWS SDK) | ✅ `@aws-sdk/client-s3` + S3 storage; Ghost(Pro) |
| Licence | MIT | MIT |
| Contribution gate | No CLA/DCO. Comment to claim; first PR gets `needs-vouch` (maintainer reviews; **nothing auto-closed**) | CLA-like licence grant clause (includes employer-permission representation); no click-sign/DCO |
| Health (25 Dec) | 10.2k★ · pushed 24 Dec | 56.1k★ · commit 25 Dec |

**Stack score:** both **7.5/8**. ClickStack wins on "logs" and contribution access; Ghost wins on Knex and AWS.

---

## 1. ClickStack — what to do first

**Progress (25 Dec 2026):** cloned to `OpenSource/repos/ClickStack` at `0a6d5c8`; branch `agent/fix-4027-multi-json-alias`; commit `eae6687` has the one-line fix + regression test + changeset; 3,927 common-utils tests + tsc/lint/knip pass. **Claim comment posted; fork pushed; [PR #4028](https://github.com/ClickHouse/ClickStack/pull/4028) open** (`needs-vouch`, mergeable; `check-pr` + Cursor Bugbot pass; claude-review/deep-review pending; Vercel needs team authorization — non-UI, ignore). Full packet: [CLICKSTACK-4027.md](CLICKSTACK-4027.md).

**Repo:** [ClickHouse/ClickStack](https://github.com/ClickHouse/ClickStack) · **Docs/CONTRIBUTING:** [CONTRIBUTING.md](https://github.com/ClickHouse/ClickStack/blob/main/CONTRIBUTING.md)
**Stack evidence:** [api/package.json](https://github.com/ClickHouse/ClickStack/blob/main/packages/api/package.json) (express, TS 6, `@clickhouse/clickstack-node`, Node ≥22.16) · [app/package.json](https://github.com/ClickHouse/ClickStack/blob/main/packages/app/package.json) (React 19, Next 16, TS 6, `@codemirror/lang-sql`) · [docker-compose.dev.yml](https://github.com/ClickHouse/ClickStack/blob/main/docker-compose.dev.yml) · `.github/workflows/` (20) · MIT.
**Why you:** ClickStack is what you used at Berkadia in spirit — ELK/Datadog-style logs, traces, metrics, dashboards — but the API is Node/Express and the UI is React/TS. The queries you write are real SQL over ClickHouse. It keeps your observability mental model *and* your TS/React/Node hands sharp.

### Two clearly free issues (verified 25 Dec 2026)

| Issue | Created | Claim check | Effort | Why it fits |
|---|---|---|---|---|
| **[#4027 — Opening a row fails when an alias reads two JSON paths](https://github.com/ClickHouse/ClickStack/issues/4027)** | 24 Dec 2026 | OPEN · unassigned · **0 comments** · no linked PR · label `external` | S–M | Crisp repro: JSON column + alias `concat(LogAttributes.a, LogAttributes.b) AS both` → ClickHouse error `__hdx_json_replacement_0` when opening a row. React/TS row-viewer + SQL alias handling. |
| **[#4016 — Chart explorer silently drops rows after 4,000 when downloading a table as CSV](https://github.com/ClickHouse/ClickStack/issues/4016)** | 22 Dec 2026 | OPEN · unassigned · 0 comments · no linked PR — **but the reporter ends with "I'd like to work on this" → treat as claimed; do not take** | S–M | Interesting bug, but not ours to take. |

**Gate before coding (read the CONTRIBUTING):**
- The two issues are **not yet marked `Accepting PR`** (they are `external`, pre-triage). New issues normally start as `Needs Feedback`; a maintainer swaps to `Accepting PR` when the direction is agreed. **Comment first** with a 2–3 line plan and wait for a maintainer nod.
- First PR gets a `needs-vouch` label; a maintainer vouches after seeing a real PR. Nothing is auto-closed. **One open PR at a time** until vouched (then 3).
- **No CLA/DCO** found in CONTRIBUTING.
- **Setup:** Node ≥22, Yarn 4, Docker. `yarn dev` runs API + Next.js + OTel collector + ClickHouse + DocumentDB in Docker. `yarn app:dev:local` = frontend only against demo data. Reproduce on play.hyperdx.io first.
- **Risk:** both issues are pre-triage; maintainers may re-scope. If they decline, ask which issue they want (`Accepting PR` label, or Discord) — don't open a PR against `Needs Feedback`.

---

## 2. Ghost — take this if you want Knex

**Repo:** [TryGhost/Ghost](https://github.com/TryGhost/Ghost) · **CONTRIBUTING:** [.github/CONTRIBUTING.md](https://github.com/TryGhost/Ghost/blob/main/.github/CONTRIBUTING.md)
**Stack evidence:** Knex + knex-migrator in [ghost/package.json](https://github.com/TryGhost/Ghost/blob/main/ghost/package.json) · [configure-knex.ts](https://github.com/TryGhost/Ghost/blob/main/ghost/core/server/data/db/configure-knex.ts) · React 18 + TS in [clients/admin/package.json](https://github.com/TryGhost/Ghost/blob/main/clients/admin/package.json) · [Dockerfile.production](https://github.com/TryGhost/Ghost/blob/main/Dockerfile.production) · [.github/workflows/ci.yml](https://github.com/TryGhost/Ghost/blob/main/.github/workflows/ci.yml) · `@aws-sdk/client-s3` in ghost/package.json · [logger.ts](https://github.com/TryGhost/Ghost/blob/main/framework/foundation/src/logging/logger.ts).
**Why you:** it is the only candidate that hits **Knex + React + Node/TS + Docker + GitHub Actions + AWS S3**. And issue #34335 is literally about a **Knex-generated SQL statement leaking through an API error path** — if that is the kind of depth you want, this is it. Node 26.15.1, pnpm, Docker dev.

### Free Ghost issues (verified 25 Dec 2026)

| Issue | Created | Claim check | Effort | Note |
|---|---|---|---|---|
| **[#33737 — llms.txt: make the 20-page limit configurable (or raise it), allow excluding pages](https://github.com/TryGhost/Ghost/issues/33737)** | 4 Dec 2026 | OPEN · unassigned · **0 comments** · no linked PR · `needs:triage` | S–M | Owner found `PAGES_LIMIT = 20` in `ghost/core/frontend/services/llms/service.js`; config plumbing + tests. Safer first PR than #34335. |
| **[#34335 — Verbose Error Message Leaks SQL Query](https://github.com/TryGhost/Ghost/issues/34335)** | 21 Dec 2026 | OPEN · unassigned · **0 comments** · no linked PR · `needs:triage` | S–M | 422 from Content API includes the compiled **knex** SQL + MySQL error in `context`; suggested fix: validate datetime filter, return generic ValidationError. **Security-adjacent** — comment first; maintainers may prefer to handle it themselves. |

**Caveats:**
- **Licence-grant clause:** CONTRIBUTING §"Contributor License Agreement": you grant The Ghost Foundation an irrevocable, sublicensable, transferable licence (incl. proprietary/commercial use) and represent you have employer permission/waiver. **Read before contributing**; no click-sign/DCO.
- Fresh Ghost bugs usually get a PR within hours/days (agent checked ~20); these two stayed free. **Move fast; comment first.**
- No log-viewer UI; logs = structured `@tryghost/logging` + Sentry. React is the admin app; public themes are not React.

---

## 3. Why not the others (verified)

| Project | Why not now |
|---|---|
| **[Trigger.dev](https://github.com/triggerdotdev/trigger.dev)** | Great logs/React/Node/AWS fit (7.5/8, Apache-2.0) and free bugs #5207/#5214 — **but CONTRIBUTING requires a vouch *before* any PR**: "PRs from unvouched users are automatically closed… extremely unlikely unless you are already known to the Trigger.dev team". Not a first-contribution target. |
| **[Activepieces](https://github.com/activepieces/activepieces)** | TS/React/Node/TypeORM/Docker/logs/AWS — but CONTRIBUTING: **"We've temporarily paused unsolicited pull requests from outside the core team"**; non-member PRs auto-close. Out. |
| **[Backstage](https://github.com/backstage/backstage)** | Best pure stack (Knex, React, Node, Docker, AWS, Apache-2.0, DCO; 7.5/8) but **no clean code starter** on 25 Dec: strict GFI = 2 docs-only (#13402 74 comments, #31749 adoption stories); fresh bugs #37740 (maintainer: intentional), #37757 (hold), #37722 (claimed), #37583 (hold). Watch; contribute later. |
| **[Strapi](https://github.com/strapi/strapi)** | Knex + React + Node + winston + S3, 7/8; **CLA required**; 0 open GFI; 16 of 18 fresh bugs already had linked PRs. Free but deep: #28635 (MCP update replaces dynamic zones), #28709 (bulk publishing). Not a gentle start. |
| **[Dokploy](https://github.com/Dokploy/dokploy)** | 7.5/8 for Docker/logs/CI/CD/cloud + TS/React/Node + Drizzle (not Knex); built-in log viewer, AWS CloudWatch/Route53/SSM/S3. 281 open unassigned/unlinked issues, but **no claim-checked free issue verified yet** (#6364 is a docs issue with only a Linear linkback). Good watch; not the first bet. |
| **[OpenSearch Dashboards](https://github.com/opensearch-project/OpenSearch-Dashboards)** | Most literal ELK stack mirror (TS, React 18, Node 22 Hapi, OpenSearch SQL/PPL, Docker, AWS SDK, Apache-2.0, DCO; 8/8) — but **no free starter**: 36 strict-unclaimed GFI, newest Mar 2024; top ones claimed. Watch `good first issue`. |
| **[SigNoz](https://github.com/SigNoz/signoz)** | Good logs domain + 2 free fresh issues (#14051, #14142), but backend is **Go**; Node only builds frontend → 6.5/8. Runner-up if you accept Go. |
| **[Grafana](https://github.com/grafana/grafana)** | AGPL-3.0 + CLA + signed commits; strict GFI = 2, both claimed. Reject for a bank employee. |
| **[Unleash](https://github.com/Unleash/unleash)** | Knex + React + TS, but **AGPL-3.0 + CLA**, no AWS, thin issue supply (17 open issues; #12843 is bot-triaged "tracked internally"). Reject. |
| **Kibana / PostHog / Sentry / OpenObserve / Uptime Kuma** | Heavy/Elastic licence; PR-first + Python backend; FSL; Vue+Rust; Knex but Vue (not logs). See research files. |

---

## 4. Next moves (10 minutes, now)

1. **Monitor [PR #4028](https://github.com/ClickHouse/ClickStack/pull/4028)** — claim comment is posted; wait for `/vouch` and review comments. Run `gh pr checks 4028 -R ClickHouse/ClickStack`; reply and push follow-up commits (no force-push). Keep one open PR. Do not take #4016 — its reporter asked to work on it.
2. **While waiting:** set up `yarn app:dev:local` (frontend only, no Docker) and read the touched row-viewer/CSV code. Do **not** open a PR against a `Needs Feedback` issue.
3. **If they decline or you want Knex:** comment on Ghost [#33737](https://github.com/TryGhost/Ghost/issues/33737) (safer) or [#34335](https://github.com/TryGhost/Ghost/issues/34335) (security-adjacent). Ask before starting #34335.
4. **Do not** start Trigger.dev, Activepieces, or any claimed issue; keep the 6 open PRs (revive queue) in [OPEN-PRS.md](OPEN-PRS.md) in play — that is still the fastest PR to your name.

**Board cards:** `oss-030` (pick ClickStack vs Ghost, S0), `oss-031` (ClickStack #4027, S1), `oss-032` (ClickStack #4016 — skip: reporter-claimed), `oss-033` (Ghost #33737 fallback, S2). Rebuild: `python3 OpenSource/build_board.py`.

---

## 5. Evidence & caveats

- Raw research: [stack-match-apps.md](research/stack-match-apps.md) (Ghost/Trigger/Strapi/Backstage/Dokploy/Logto/Unleash/Twenty/Langfuse/Payload scorecards) · [stack-match-observability.md](research/stack-match-observability.md) (ClickStack/SigNoz/OSD/Kibana/Grafana/PostHog/Sentry/OpenObserve/Uptime Kuma).
- **Lead corrections to the apps report:** Trigger.dev requires vouch (dropped); Activepieces has paused outside PRs (dropped). See the addendum in that file.
- Issue checks: HTML page → embedded JSON → state, assignees, linked PRs (open + closed), comment bodies. Snapshot **25 Dec 2026**; re-open the issue before commenting.
- Stars/licence: repo pages 25 Dec 2026. TypeScript versions / Node versions from `package.json`/`.nvmrc` read today. **CLAs:** ClickStack — none found; Ghost — licence grant clause; Strapi — CLA; Trigger/Activepieces — gates as quoted above. Not legal advice.
- **Knex reality:** no logs-first candidate uses Knex; the two exact Knex + React candidates are Ghost and Backstage (and Strapi). Choose based on whether "watch logs" or "Knex" is the non-negotiable.

*Last updated: 25 Dec 2026.*
