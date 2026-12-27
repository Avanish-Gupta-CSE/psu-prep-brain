# Stack-match research — logs / observability (TS · React · Node · SQL · Docker · CI/CD · cloud)

**Verified:** 25 Dec 2026, ~20:20–20:35 IST · **Slice:** logs/observability projects matching Avanish's stack (TS, React, Node, SQL, Docker, CI/CD, AWS/cloud).
**Companions:** [`PROJECT-SHORTLIST.md`](../PROJECT-SHORTLIST.md) §2 · [`AVAILABILITY-CHECK.md`](AVAILABILITY-CHECK.md) (22 Dec) · [`js-node.md`](js-node.md) · [`python-cloud.md`](python-cloud.md).
**Method (read-only; no comments / claims / pushes):** repo metadata + `releases.atom`; raw `package.json`, `go.mod`, `Dockerfile`, `CONTRIBUTING`, `LICENSE`; repo file trees; GitHub issue-search API (`is:issue is:open no:assignee -linked:pr label:"…"` and `created:>=2026-12-08`); then each candidate's HTML page → embedded JSON (`payload.issueViewerRoute…issue`) for `state`, `assignedActors`, `linkedPullRequests`, labels, and comment text. Search API hit its 10/min limit partway through; no fact below relies on a rate-limited call.
**Legend:** ✅ verified today from repo file · ◐ partial · ✗ verified absent · n/v not verified today · **bold** = verdict.

---

## 0. Verdict first

**Best project for this exact stack: [ClickHouse/ClickStack](https://github.com/ClickHouse/ClickStack) (the repo formerly at `hyperdxio/hyperdx`, now redirected).**
10.2k★ · MIT · pushed 24 Dec 2026 · latest package releases 14 Dec 2026 (`@hyperdx/*` 2.49.0 line; `packages/api` version 2.49.0) · ~3,000 tree entries. TypeScript/React 19 + Next.js, **Node/Express API**, **ClickHouse SQL** (raw SQL charts + SQL editor), Docker Compose, GitHub Actions, and it is a logs-first observability product (logs, traces, metrics, session replay). Only gap: no AWS SDK in the tree — the cloud story is **ClickHouse Cloud**, not AWS.

**Best available first issues (verified free, 25 Dec 2026):**
| Issue | Created | Claim-check (25 Dec, 20:30 IST) | Labels | Effort guess |
|---|---|---|---|---|
| [ClickStack #4027 — Opening a row fails when an alias reads two JSON paths](https://github.com/ClickHouse/ClickStack/issues/4027) | 24 Dec 2026 (21:18 UTC) | **OPEN · unassigned · 0 linked PRs · 0 comments** | `external` only | S–M |
| [ClickStack #4016 — Chart explorer silently drops rows after 4,000 when downloading a table as CSV](https://github.com/ClickHouse/ClickStack/issues/4016) | 22 Dec 2026 (17:35 UTC) | **OPEN · unassigned · 0 linked PRs · 0 comments** | `external` only | S–M |

Both are fresh, have repro steps and no visible claimant. **Caveat:** neither carries `Accepting PR` yet (nor `Needs Feedback`). ClickStack's `CONTRIBUTING.md` says "Comment to claim it … then open your PR" and only forbids PRs against `Needs Feedback` issues — so comment to claim first and let a maintainer confirm. Its only `good first issue` (#3205) is already taken.

**Runner-up 1 — [SigNoz](https://github.com/SigNoz/signoz):** best domain fit (OTel-native logs/traces/metrics, Datadog/ELK mental model) and **two free fresh issues**; backend is Go, so the Node box is only the frontend build — [/14051](https://github.com/SigNoz/signoz/issues/14051) (19 Dec, 0 comments) and [/14142](https://github.com/SigNoz/signoz/issues/14142) (23 Dec, 1 comment from the reporter only).
**Runner-up 2 — [OpenSearch Dashboards](https://github.com/opensearch-project/OpenSearch-Dashboards):** the most literal stack mirror (TS · React 18 · Node 22 Hapi server · OpenSearch SQL · Docker · Actions · AWS SDK) — but **no genuinely free starter today**: 36 strict-unclaimed GFIs, newest created Mar 2024; the top ones are claimed. Watch the label; enter via docs/tests.

**SQL reality check (asked explicitly):** *no* candidate uses a relational query builder like **Knex** in a React app except **Uptime Kuma** (Knex 3.3 + SQLite/MySQL/Postgres, but Vue 3 UI, uptime pings — not a log viewer). The log tools use **analytics/search SQL**: ClickStack and SigNoz (and PostHog) run **ClickHouse SQL**; OpenSearch Dashboards runs **OpenSearch SQL** + PPL; Kibana runs **ES|QL** + Elasticsearch SQL. Those are SQL engines over logs, not Knex-on-Postgres. Treat the SQL box as satisfied by "SQL query engine you can work in", not by ORM-style code.

---

## 1. Stack scorecard (verified 25 Dec 2026)

Score = verified boxes; `◐` = 0.5, `n/v` = 0. Out of 8: TS · React · Node server · SQL · Docker · Logs · CI/CD · Cloud.

| Project (★ · licence) | TS | React | Node server | SQL — exactly what | Docker | Logs | CI/CD | Cloud | Match | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| **[ClickStack](https://github.com/ClickHouse/ClickStack)** · 10.2k ★ · MIT | ✅ | ✅ React 19 | ✅ Express 4 / Next (Node ≥22.16) | **ClickHouse SQL** — raw SQL, `sqlstring`; no Knex | ✅ | ✅ OTel logs/traces/metrics + replay | ✅ 20 GH workflows | ◐ ClickHouse Cloud; `aws4` dep, no AWS SDK | **7.5/8** | **BEST — 2 free issues** |
| **[SigNoz](https://github.com/SigNoz/signoz)** · 32.9k ★ · MIT (`ee/` excl.) | ✅ | ✅ React 18 | ◐ Node only builds frontend; API is Go/Gin | **ClickHouse SQL** (`go-sqlbuilder`) + SQLite | ✅ | ✅ OTel logs/traces/metrics | ✅ GH Actions | ✅ AWS SDK go v2 in `go.mod` (indirect) | 7.5/8 | **Runner-up — 2 free issues** |
| **[OpenSearch Dashboards](https://github.com/opensearch-project/OpenSearch-Dashboards)** · 2.2k ★ · Apache-2.0 | ✅ | ✅ React 18 | ✅ Hapi 21 on Node 22 | **OpenSearch SQL** (experimental, Explore) + PPL; no Knex | ✅ | ✅ Discover/Explore logs | ✅ 16 GH workflows | ✅ AWS SDK v3 (STS/Bedrock/credentials) + OpenSearch Service | **8/8** | **Runner-up — no free starter** |
| [Kibana](https://github.com/elastic/kibana) · 21.5k ★ · Elastic triple / ELv2 | ✅ | ✅ React 18 | ✅ Hapi on Node 24.24 | **ES\|QL** + ES SQL parsers (`@elastic/esql`, `@appland/sql-parser`) | n/v (no root Dockerfile) | ✅ | ✅ Buildkite (`.buildkite`) + GH workflows | ✅ Elastic Cloud; AWS Bedrock SDK | 7/8 | Watch only — heavy, no fresh free |
| [Grafana](https://github.com/grafana/grafana) · 78.6k ★ · **AGPL-3.0** | ✅ | ✅ | ✗ Go backend | via data-source SQL; internal DB n/v | ✅ | ✅ | ✅ | ✅ Grafana Cloud | 6/8 | **Reject** — AGPL + CLA + signed commits; 0 free GFI |
| [PostHog](https://github.com/PostHog/posthog) · 41.8k ★ · MIT core (`ee/` excl.) | ✅ | ✅ | ✅ Node 26 services + **Python/Django** | **ClickHouse SQL** + Postgres (Django ORM) | n/v (root compose 404) | ✅ `products/logs`, `apm`, `tracing` exist | n/v today | ✅ boto3/aioboto3, AWS | 6/8 | Wildcard — free fresh bugs but PR-first |
| [Sentry](https://github.com/getsentry/sentry) · 46.0k ★ · **FSL-1.1-Apache-2.0** | ✅ | ✅ | ◐ Python/Django + Rust Relay | ClickHouse (Snuba) + Postgres | n/v (self-host repo) | ✅ error tracking/logs | n/v today | ✅ Sentry SaaS | 5.5/8 | Watch/reject — FSL, 0 strict GFI |
| [OpenObserve](https://github.com/openobserve/openobserve) · 23.5k ★ · **AGPL-3.0** | ✅ | ✗ **Vue 3.5** | ✗ Rust backend | SQL engine (n/v) | n/v today | ✅ | n/v today | n/v | 2/8 | Reject — Vue + Rust |
| [Uptime Kuma](https://github.com/louislam/uptime-kuma) · 95.9k ★ · MIT | ✅ | ✗ **Vue 3.5** | ✅ Express | ✅ **Knex 3.3** (better-sqlite3 / mysql2 / pg) | n/v today | ✗ uptime pings | n/v today | n/v | 3/8 | Only Knex project — wrong UI, not logs |
| [Elastic APM Server](https://github.com/elastic/apm-server) · 1.3k ★ · Apache-2.0 / ELv2 | ✗ | ✗ | ✗ Go | ES queries (n/v) | n/v | ✅ APM | n/v today | ✅ Elastic Cloud | 2/8 | Reject — Go only |

**Health snapshot (25 Dec 2026):** ClickStack pushed 24 Dec, 10,184★; SigNoz pushed 25 Dec, v0.157.2 (23 Dec); OSD pushed 23 Dec, 2.19.9 (14 Dec) & 3.10.0 (27 Nov), root `package.json` 3.11.0; Kibana pushed 25 Dec, 9.5.9 (22 Dec); Grafana pushed 25 Dec, 13.4.1 (22 Dec); PostHog pushed 22 Dec, latest tags 9 Dec; Sentry pushed 25 Dec, 26.12.2 (23 Dec); OpenObserve pushed 25 Dec, v1.3.0 (24 Dec); Uptime Kuma pushed 25 Dec, 2.5.13 + 3.0.0-beta.4 (1 Dec); APM Server pushed 24 Dec, 9.5.9 (22 Dec).

> **Count caveat:** the 22 Dec file's "raw GFI" counts were `label:"good first issue"` only. Today's counts below add `no:assignee -linked:pr`, so they are **not like-for-like**: OSD 82→36, Kibana 96→47, Grafana 15→2, SigNoz 7→0, Sentry 3→0. The drop is the claim/linked-PR filter, not a change in repo labels.

---

## 2. Top 3 in detail

### 2.1 ClickStack — best exact stack, genuinely free fresh issues

**Why Avanish:** it is the closest thing to "ELK + Datadog you could ship code in" that also runs a Node API and a React UI. Logs arrive through an OTel collector into ClickHouse (`docker/otel-collector/schema/seed/00002_otel_logs.sql`), the API queries them, the app is a log search/chart/dashboard UI. 2.4k fewer files than OSD (2,996 in tree) and no Go requirement for the API.

**Evidence (all read 25 Dec 2026):**
- `packages/app/package.json` — `next ^16.4.5`, `react ^19.2.3`, `typescript ^6.0.3`, `@codemirror/lang-sql`, `sql-formatter`, `@clickhouse/click-ui`.
- `packages/api/package.json` — `express ^4.19.2`, `typescript ^6.0.3`, `mongoose ^6.13.13`, `@clickhouse/clickstack-node`, `sqlstring`; `engines.node >=22.16.0`. `.nvmrc` = `22.23.5`.
- SQL: raw SQL charts (`packages/app/src/components/ChartEditor/RawSqlChartEditor.tsx`) and API query tools (`packages/api/src/mcp/tools/query/sql.ts`); metadata lives in MongoDB/DocumentDB (mongoose) — **not** Postgres, **no Knex**.
- Docker: `docker-compose.yml`, `docker-compose.dev.yml`, `docker-compose.ci.yml`, `docker/hyperdx/Dockerfile`, `docker/otel-collector/Dockerfile`. CI: 20 files in `.github/workflows/` (`main.yml`, `docker-build.yml`, `e2e-tests.yml`, …). MIT (`LICENSE`: "MIT License, Copyright (c) 2023 DeploySentinel, Inc.").
- Cloud: ClickHouse Cloud is the hosted product; `aws4` is the only AWS-flavoured dep (no `@aws-sdk/*` in api/app) → **AWS n/v/partial**.

**Contribution opening — claim-checked 25 Dec 2026 (HTML embedded JSON):**
- Strict GFI query → **1**: [#3205 Dashboard tiles … no sign they are refreshing](https://github.com/ClickHouse/ClickStack/issues/3205). **Claimed** — @Harshul1484 took it; PRs #3221/#3224; maintainer merged the heatmap slice. **Skip.**
- Open `Accepting PR` → **1**: [#3763](https://github.com/ClickHouse/ClickStack/issues/3763) assigned to maintainer @brandon-pereira. **Skip.**
- Fresh scan (`created:>=2026-12-08`, open, unassigned, no linked PR) → 7 issues: **2 free, 1 comment-touched, 4 gated**:
  - ✅ [#4027](https://github.com/ClickHouse/ClickStack/issues/4027) — created 24 Dec, `external`, OPEN · `assignedActors: []` · `linkedPullRequests: []` · 0 comments. Crisp repro (JSON column + alias of two paths → `__hdx_json_replacement_0` error).
  - ✅ [#4016](https://github.com/ClickHouse/ClickStack/issues/4016) — created 22 Dec, `external`, OPEN · unassigned · no PR · 0 comments. Repro on `play.hyperdx.io`; CSV export cuts at 4,000 rows.
  - ❌ #4015 — 1 comment: @atokim4 already tried mongoose 9.13.5 and reports results → treat as claimed/touched.
  - ❌ #4022, #4026, #4013, #3921 — carry `Needs Feedback`; CONTRIBUTING says **don't** start a PR.
  - ⚠️ Neither free issue has `Accepting PR`; CONTRIBUTING: "Comment to claim it so two people don't duplicate work, then open your PR", and only `Needs Feedback` is off-limits. Claim in a comment, then proceed if no one objects.

**Onboarding (CONTRIBUTING.md, read 25 Dec):** Node ≥22, Yarn 4, Docker. `yarn dev` → Node API + Next.js + OTel collector + ClickHouse + DocumentDB in Docker; `yarn app:dev:local` = frontend-only against demo data (no Docker); `yarn dev:unit`; `make e2e`; `yarn dev:down`. **Vouching:** first PR gets `needs-vouch`, a maintainer `/vouch`es it; **one open PR at a time** (three once vouched), drafts don't count. No CLA/DCO wording found in CONTRIBUTING (grep for CLA/DCO: no match); `AI` help must be disclosed/understood per the "why we do this" note.
**Risks:** the two free issues are pre-triage (`external` only) — maintainers may re-scope; first-PR vouching means no parallel PRs; reproduction is mandatory (use `play.hyperdx.io`); small maintainer bench vs SigNoz/Grafana.

### 2.2 SigNoz — runner-up, best observability domain + free fresh issues

**Why Avanish:** OTel-native logs/traces/metrics; the UI work (React 18/TS, query builder, dashboards, alerting) is exactly ELK/Datadog muscle memory. The catch: the API is **Go (Gin)** — the Node SDK only builds the frontend. So it is a partial stack match (no Node server), but a very strong "logs" match.

**Evidence:** `frontend/package.json` — `react 18.2.0`, `typescript 5.9.3`, `@monaco-editor/react`, `@sentry/react`, `engines.node >=22.12.0`, `pnpm >=10 <11`. `go.mod` — `go 1.27.0`, `github.com/ClickHouse/clickhouse-go/v2 v2.47.0`, `github.com/huandu/go-sqlbuilder v1.39.1`, `github.com/gin-gonic/gin v1.11.0`, `clickhouse-sql-parser`, `aws-sdk-go-v2` (indirect). Dockerfiles at `cmd/community/Dockerfile`, `cmd/enterprise/Dockerfile`; local stack via `.devenv/docker/{clickhouse,postgres,signoz-otel-collector}/compose.yaml`; CI `.github/workflows/{goci.yaml,jsci.yaml,e2eci.yaml,…}`. Licence MIT outside `ee/` and `cmd/enterprise/`. 32,900★ · v0.157.2 (23 Dec 2026) · pushed 25 Dec.

**Contribution opening — claim-checked 25 Dec 2026:**
- Strict GFI (`no:assignee -linked:pr`) → **0**. All 7 labelled GFIs are assigned or linked.
- Fresh scan (created ≥ 8 Dec) → 11; **2 free**:
  | Issue | Created | Claim-check | Labels | Effort |
  |---|---|---|---|---|
  | [#14051 — feat(authn): allow self sign-up for users with an approved email domain](https://github.com/SigNoz/signoz/issues/14051) | 19 Dec 2026 (13:03 UTC) | **OPEN · unassigned · no linked PR · 0 comments** | none | M (Go authn + UI) |
  | [#14142 — Alert rule changes are not synced to other replicas until restart](https://github.com/SigNoz/signoz/issues/14142) | 23 Dec 2026 (03:50 UTC) | **OPEN · unassigned · no linked PR · 1 comment = the reporter's own design options** ("None is prototyped or tested") | none | M–L (Go alert manager) |
- Claimed/avoid: #14148 (RaviDasari asks to pick up), #14049 (rahulsjha), #13975 (gativarshney, PR #14175), #13931/#13912 (maintainer go-ahead to thisisvaishnav), #13887 (SyedMoin-lab), #13926/#13899 (requests awaiting maintainer), #13999 (repro posted by chiragdhunna).

**Onboarding:** Go 1.27 + Node ≥22.12/pnpm 10; `Makefile`; `.devenv` compose; Conventional Commits; `CONTRIBUTING.md` points at `docs/contributing/development.md`. No CLA/DCO mention found in CONTRIBUTING (n/v). **Risks:** Go for any backend issue; the two free issues are unlabelled (not "blessed"); #14051 is a feature, get a maintainer nod before a big PR.

### 2.3 OpenSearch Dashboards — runner-up, most exact ELK/React/Node stack, no free starter

**Why Avanish:** essentially the Kibana UI with an Apache-2.0 licence: React 18/TS 6, Node 22 Hapi server, OpenSearch SQL + PPL, Docker and AWS integration. Best "learn the ELK UI codebase" home. The problem is supply, not fit.

**Evidence:** `package.json` — `react ^18.2.0`, `typescript ~6.0.2`, `@hapi/hapi ^21.4.9`, `@opensearch-project/opensearch`, `@aws-sdk/client-bedrock-runtime`, `@aws-sdk/client-sts`, `@aws-sdk/credential-provider-node`, `elastic-apm-node`; `.nvmrc` 22; `Dockerfile` (Node 20.18.3) + `docs/docker-dev/docker-compose.yml`; `.github/workflows/` 16 files incl. `build_and_test_workflow.yml`; `CONTRIBUTING.md` requires **DCO sign-off**; Apache-2.0 (`LICENSE.txt`). SQL: `docs/plugins/explore/sql-support.md` — SQL in Explore is **experimental**, requires an **Analytics Engine (V3)** data source (legacy SQL plugin fails on the CTE time filter); `packages/osd-antlr-grammar/src/opensearch_sql` ships the SQL grammar. No Knex. 2,168★ · 2.19.9 (14 Dec) · pushed 23 Dec.

**Contribution opening — claim-checked 25 Dec 2026:**
- Strict GFI (`no:assignee -linked:pr`) → **36**; newest created **13 Mar 2024** (no 2025/2026 starter). Prior 22 Dec check: 0 GFIs created since 22 Dec 2025.
- Checked: [#6133 In Discover view, select _source together with one or more other fields](https://github.com/opensearch-project/OpenSearch-Dashboards/issues/6133) — **two claimants** (ChethankumarGS, stefanzmf) → skip. [#5910 Logging on JSON format](https://github.com/opensearch-project/OpenSearch-Dashboards/issues/5910) — maintainer @abbyhu2000: "a good idea, and can be picked up by anyone", but Feb 2024, 5 comments, and `logging.json: true` already answers it → low-value/stale.
- **No clean labelled starter today.** Alternate entry: watch `good first issue` (fresh arrivals), or a docs/test PR around the experimental Explore SQL support (`docs/plugins/explore/sql-support.md` + `sql_ppl` cypress specs) after asking on an issue. DCO required.
- Onboarding: Node 22, Yarn 1.22 (`yarn osd bootstrap` / `yarn start --dev` from `package.json` scripts; `yarn test:jest`, `yarn typecheck`); Docker dev docs. **Risks:** large build (18,888 tree entries), stale starter pipeline, SQL feature gated by server version, review bandwidth.

---

## 3. Watch / reject list

| Project | Why not now | What would change it |
|---|---|---|
| **Kibana** | Exact stack but heavy (Node 24.24, pnpm 12.17, giant monorepo, Buildkite + GH workflows, Elastic triple/ELv2 licence, Elastic CLA); 47 strict GFI, newest Sep 2025; checked #233739 (2 claimants) and #214725 (slices claimed, PR #292408). | Fresh unclaimed `good first issue`; after CLA review. |
| **Grafana** | AGPL-3.0 + CLA + signed commits required since 22 Jun 2026 (CONTRIBUTING); strict GFI = 2, **both comment-claimed** (#73984 epic, 10 comments; #59705, 8 comments, maybe already fixed/moved to `grafana-prometheus-datasource`, auto-stale). | A genuinely free labelled issue and employer legal OK. |
| **PostHog** | Wildcard: TS/React + Node services + ClickHouse + Postgres + AWS + `products/logs` exists. But **no `good first issue`/`help wanted` labels in use** (both searches → 0), backend is Python/Django, and contribution is **PR-first** ("We don't assign issues… just create a pull request"); fork PRs get **no backend CI** and a PostHog engineer re-creates the branch. 38 fresh issues since 8 Dec, many 0-comment (e.g. #150539, #150527, #150520, #150514, #150508, #150487, #150474, #150445) — open field, but no curated starter funnel. | Someone triages a starter label; you're happy with Python + ClickHouse and no CI on your fork. |
| **Sentry** | FSL-1.1-Apache-2.0 (not OSI MIT/Apache); 0 strict GFI, 1 stale help-wanted (#53125, 2023, "Waiting for Product Owner"); Python/Django + Rust backend. | Licence review + a live starter issue. |
| **OpenObserve** | AGPL-3.0, Rust backend, **Vue 3** frontend (not React). | — |
| **Uptime Kuma** | Only project with **Knex** (3.3 + SQLite/MySQL/pg, Express, Node ≥26.2, TS) — but Vue 3 UI and uptime pings, not logs. GFI #646 is a 2021 issue with 33 comments; help-wanted are old feature requests. | If a React frontend or logs feature lands; Knex practice only. |
| **Elastic APM Server** | Go only, no React/Node. | — |
| Not sized this pass | Elasticsearch (Java), OpenSearch (Java), ClickHouse server (C++), `clickhouse-js` (Node client), Parseable, Quickwit — no time; **not evaluated**, do not infer fit. | Next slice. |

**Couldn't verify today:** exact `fresh` issue counts for OSD/Kibana (search API rate-limited mid-run); Docker presence for Kibana (no root Dockerfile), PostHog (root `docker-compose.yml` → 404), Sentry/OpenObserve/Uptime Kuma; CLA/DCO for SigNoz; AWS usage inside ClickStack beyond the `aws4` dependency.

---

## 4. Suggested next action (for Avanish)

1. **Today:** on ClickStack, comment on **#4027** (or #4016) with a one-line plan + "happy to open a PR" (no `Needs Feedback`, 0 comments). If no maintainer objects, `yarn app:dev:local` → reproduce on `play.hyperdx.io` → PR referencing the issue (first PR gets `needs-vouch`; one open PR).
2. **Parallel watch:** subscribe to `good first issue` on OpenSearch Dashboards (best stack match once a fresh one lands) and `help wanted`/fresh on SigNoz.
3. **Don't** chase ClickStack #3205, Grafana #73984/#59705, Kibana #233739/#214725, OSD #6133, SigNoz #14148/#14049/#13975 — all claimed.
4. Re-run the claim-check on the chosen issue **before** commenting (state moves daily).

---

## 5. Sources (all fetched 25 Dec 2026)

**Repos / files**
- ClickStack: [repo](https://github.com/ClickHouse/ClickStack) · [CONTRIBUTING](https://github.com/ClickHouse/ClickStack/blob/main/CONTRIBUTING.md) · [api package.json](https://github.com/ClickHouse/ClickStack/blob/main/packages/api/package.json) · [app package.json](https://github.com/ClickHouse/ClickStack/blob/main/packages/app/package.json) · [docker-compose.dev.yml](https://github.com/ClickHouse/ClickStack/blob/main/docker-compose.dev.yml) · [LICENSE](https://github.com/ClickHouse/ClickStack/blob/main/LICENSE) · [issues: good first issue](https://github.com/ClickHouse/ClickStack/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) · #4027 · #4016 · #4022 · #4026 · #4013 · #4015 · #3921 · #3205 · #3763 · `.github/workflows/`
- SigNoz: [repo](https://github.com/SigNoz/signoz) · [CONTRIBUTING](https://github.com/SigNoz/signoz/blob/main/CONTRIBUTING.md) · [go.mod](https://github.com/SigNoz/signoz/blob/main/go.mod) · [frontend package.json](https://github.com/SigNoz/signoz/blob/main/frontend/package.json) · [LICENSE](https://github.com/SigNoz/signoz/blob/main/LICENSE) · issues #14051 · #14142 · #14148 · #14049 · #13975 · #13931 · #13912 · #13887 · #13926 · #13899 · #13999
- OpenSearch Dashboards: [repo](https://github.com/opensearch-project/OpenSearch-Dashboards) · [package.json](https://github.com/opensearch-project/OpenSearch-Dashboards/blob/main/package.json) · [CONTRIBUTING](https://github.com/opensearch-project/OpenSearch-Dashboards/blob/main/CONTRIBUTING.md) · [SQL support doc](https://github.com/opensearch-project/OpenSearch-Dashboards/blob/main/docs/plugins/explore/sql-support.md) · [Dockerfile](https://github.com/opensearch-project/OpenSearch-Dashboards/blob/main/Dockerfile) · issues #6133 · #5910
- Kibana: [repo](https://github.com/elastic/kibana) · [package.json](https://github.com/elastic/kibana/blob/main/package.json) · [CONTRIBUTING](https://github.com/elastic/kibana/blob/main/CONTRIBUTING.md) · [LICENSE.txt](https://github.com/elastic/kibana/blob/main/LICENSE.txt) · issues #233739 · #214725
- Grafana: [repo](https://github.com/grafana/grafana) · [CONTRIBUTING](https://github.com/grafana/grafana/blob/main/CONTRIBUTING.md) · [LICENSE](https://github.com/grafana/grafana/blob/main/LICENSE) · issues #73984 · #59705
- PostHog: [repo](https://github.com/PostHog/posthog) · [CONTRIBUTING](https://github.com/PostHog/posthog/blob/master/CONTRIBUTING.md) · [package.json](https://github.com/PostHog/posthog/blob/master/package.json) · [pyproject.toml](https://github.com/PostHog/posthog/blob/master/pyproject.toml) · [LICENSE](https://github.com/PostHog/posthog/blob/master/LICENSE) · `products/logs/`
- Sentry: [repo](https://github.com/getsentry/sentry) · [LICENSE.md](https://github.com/getsentry/sentry/blob/master/LICENSE.md) · [pyproject.toml](https://github.com/getsentry/sentry/blob/master/pyproject.toml)
- OpenObserve: [repo](https://github.com/openobserve/openobserve) · [web/package.json](https://github.com/openobserve/openobserve/blob/main/web/package.json) · [LICENSE](https://github.com/openobserve/openobserve/blob/main/LICENSE)
- Uptime Kuma: [repo](https://github.com/louislam/uptime-kuma) · [package.json](https://github.com/louislam/uptime-kuma/blob/master/package.json)
- Elastic APM Server: [repo](https://github.com/elastic/apm-server) · [LICENSE.txt](https://github.com/elastic/apm-server/blob/main/LICENSE.txt)

**Issue queries run (25 Dec ~20:25–20:32 IST):** strict `repo:<r> is:issue is:open no:assignee -linked:pr label:"good first issue"` for OSD (36), Kibana (47), Grafana (2), SigNoz (0), PostHog (0), Sentry (0), ClickStack (1), OpenObserve (0), Uptime Kuma (1), APM Server (0); same with `help wanted` for PostHog (0), Sentry (1), ClickStack (0), OpenObserve (0), Uptime Kuma (11), APM Server (0); fresh `created:>=2026-12-08` for SigNoz (11), PostHog (38), ClickStack (7), OpenObserve (0); ClickStack `label:"Accepting PR"` (1, assigned). Claim-checks were done on the issue HTML pages (embedded JSON + comment bodies), not the API.

*Snapshot only — re-verify the chosen issue (state, assignees, linked PRs, latest comments) immediately before commenting. Written 25 Dec 2026.*

---

## 6. Avanish experience ↔ ClickStack (what transfers, what's new)

| Your background | ClickStack equivalent | Notes |
|---|---|---|
| ELK / Elasticsearch log search, Kibana Discover | Search page, log table + side panel, saved searches, `otel_logs` in ClickHouse | Query language is Lucene-ish search + **SQL**; charts in SQL |
| Datadog dashboards / APM | Dashboards, Chart Explorer, trace waterfall, service map, alerts | React 19 + TanStack Query/Table/Virtual, `@clickhouse/click-ui` |
| Node/Express + TypeScript | `packages/api` — Express 4, TypeScript 6, Zod-express middleware, `ts-node` | Closest code surface to your daily work |
| PostgreSQL / SQL | ClickHouse SQL (raw SQL, `sqlstring`), SQL charts + SQL editor | Dialect differs (columnar, `LIMIT BY`, JSON paths) — **not** Postgres/Knex |
| MongoDB | Metadata store = MongoDB/DocumentDB via `mongoose ^6` | Sessions/teams/alerts live here, not in SQL |
| Docker / K8s / AWS | Docker Compose dev stack; ClickHouse Cloud hosted; `aws4` | No AWS SDK; cloud = ClickHouse Cloud |
| Azure DevOps / CI | GitHub Actions (20 workflows) + Makefile e2e | Fork PR runs CI |

---

## 7. Claim-check log (exact evidence, 25 Dec 2026)

Format: `state · assignedActors.nodes · linkedPullRequests.nodes · comments → verdict`.

| Repo | Issue | Embedded-JSON reading |
|---|---|---|
| ClickStack | #3205 (only GFI) | `OPEN · [] · [] · 8 comments` → Harshul1484 claimed; PRs #3221/#3224 → **not free** |
| ClickStack | #4027 | `OPEN · [] · [] · 0 comments` → **free** |
| ClickStack | #4016 | `OPEN · [] · [] · 0 comments` → **free** |
| ClickStack | #4015 | `OPEN · [] · [] · 1 comment` (atokim4 tried mongoose 9) → touched |
| ClickStack | #4022 / #4026 / #4013 / #3921 | `Needs Feedback` labels → CONTRIBUTING says don't PR yet |
| ClickStack | #3763 (`Accepting PR`) | assignee @brandon-pereira → not free |
| SigNoz | #14051 | `OPEN · [] · [] · 0 comments`, no labels → **free** |
| SigNoz | #14142 | `OPEN · [] · [] · 1 comment` (reporter's own options) → **free** |
| SigNoz | #14148 | 1 comment @RaviDasari "I'd like to pick this up" → claimed |
| SigNoz | #14049 | 1 comment @rahulsjha "I would like to work on this one" → claimed |
| SigNoz | #13975 | gativarshney: PR #14175 → claimed |
| OSD | #6133 | 2 claimants (ChethankumarGS, stefanzmf) → claimed |
| OSD | #5910 | maintainer: "can be picked up by anyone"; stale/partly answered → weak |
| Kibana | #233739 | 2 claimants (LeonxLJX, skdas20) → claimed |
| Kibana | #214725 | iam-viru + ahcrm-core took slices; PR #292408 → claimed |
| Grafana | #73984 | 10 comments; multiple "assign me"/PRs → claimed |
| Grafana | #59705 | 8 comments; 2 claimants; auto-stale; possibly already fixed → skip |

**Free = verified** OPEN, `assignedActors.nodes == []`, `linkedPullRequests.nodes == []`, `closedByPullRequestsReferences.nodes == []`, and no claim/interest comment at read time. This is still a snapshot — re-read the page before commenting.

---

## 8. Paste-ready plan for the first ClickStack comment (do **not** send until you re-check)

> Hi — I'd like to work on this. I can reproduce it on `play.hyperdx.io` / locally (`yarn app:dev:local`) and open a PR with a regression test. Is it still free to pick up?

Then: fork → `git checkout -b fix/<short>` → reproduce → fix + test (`yarn dev:unit`, `make e2e` if relevant) → PR referencing `Closes #4027`, with before/after screenshots if UI, repro steps, and AI-use disclosure (CONTRIBUTING). First PR: expect `needs-vouch`; **one open PR** until `/vouch`. Don't open a second issue/PR while waiting.
