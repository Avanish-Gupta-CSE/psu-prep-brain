# Stack-match apps — TS + React + Node + SQL (Knex) + Docker + logs + CI/CD + cloud

**Verified:** 25 Dec 2026 (IST) · **Owner:** researcher-stack-apps (task-5) · **Slice:** full-stack apps where the repo *actually contains* the requested stack — not marketing claims.
**Read first:** [AVAILABILITY-CHECK.md](AVAILABILITY-CHECK.md) (22 Dec strict claim-check method) · [js-node.md](js-node.md) · [PROJECT-SHORTLIST.md](../PROJECT-SHORTLIST.md).
**Read-only:** no issues commented/claimed, no PRs, no pushes.

> **Lead addendum (25 Dec 2026) — contribution gates found after this report was written:** **Trigger.dev** requires a maintainer **vouch before any PR** — CONTRIBUTING says *"PRs from unvouched users are automatically closed"* and a vouch is *"extremely unlikely… unless you are already known to the Trigger.dev team"*. Do not count it as a first-contribution target. **Activepieces** CONTRIBUTING says *"We've temporarily paused unsolicited pull requests from outside the core team"* — non-member PRs auto-close. Both are dropped. **Final pick and current issues: [`../STACK-MATCH.md`](../STACK-MATCH.md).**

**Method (25 Dec 2026, all facts from repo files unless marked `n/v`):**
1. Default branch via `git ls-remote --symref`; file inventory via the GitHub git-tree API (15 repos); stack evidence read from raw `package.json`, `*.ts`, `Dockerfile`/compose, `.github/workflows`, `LICENSE`, `CONTRIBUTING.md`, `.nvmrc` on the default branch.
2. Issue supply: Search API `repo:<r> is:issue is:open` sorted by `created` (one 17-repo query + per-repo scans for Ghost, Strapi, Backstage, Logto, Trigger.dev, Dokploy), plus the strict labelled queries (`no:assignee -linked:pr label:"good first issue"` etc.).
3. **Claim-check:** each recommended issue page was fetched and its React embedded JSON parsed (`payload.issueViewerRoute.data.repository.issue`) → `state`, `assignedActors.nodes`, `linkedPullRequests.nodes` (open *and* closed), `totalCommentsCount`, `timelineItems` comments. A "linked PR" = reject; a claim comment without a maintainer go-ahead = reject.
4. Health: repo HTML (stars, licence) + `commits.atom` / `releases.atom`.

> **Snapshot, not a promise.** State can change within hours. Re-open the issue page before commenting; this file is not a claim.

---

## Verdict

**Best project for this exact stack: [Ghost](https://github.com/TryGhost/Ghost) — the only candidate with Knex + React + Node + TS + Docker + GitHub Actions + AWS S3 *and* clean, verified-free issues.**
Ghost's backend (`ghost/core`, Express) is JS/TS on **Knex** (`knex` + `knex-migrator`, `configure-knex.ts` + `raw-knex.js`); `clients/admin` is React + TS; `@tryghost/logging` + Sentry for logs; `@aws-sdk/client-s3` for storage. MIT. 56.1k ★. Commit 25 Dec, release 22 Dec.

| Rank | Project | Why | Best verified-free issue(s) (25 Dec) |
|---|---|---|---|
| **#1** | **Ghost** | Exact stack: Knex, React, Node/Express, TS, Docker, GH Actions, AWS S3 | [#34335 SQL leak](https://github.com/TryGhost/Ghost/issues/34335) · [#33737 llms.txt page limit](https://github.com/TryGhost/Ghost/issues/33737) |
| **#2** | **Trigger.dev** | Best "watch logs" match (built-in run-log viewer, OTel logs, structured logger) + AWS + Docker + React/Node; **SQL is Prisma + ClickHouse, not Knex** | [#5207 Run success % metric](https://github.com/triggerdotdev/trigger.dev/issues/5207) · [#5214 errors stuck Resolved/Ignored](https://github.com/triggerdotdev/trigger.dev/issues/5214) |
| **#3** | **Strapi** | Knex 3.3.0 + React 18 admin + Node/Koa + winston + AWS S3/SES providers; **CLA required**, Docker is compose-only | [#28635 MCP update replaces dynamic zones](https://github.com/strapi/strapi/issues/28635) · [#28709 Bulk Publishing error](https://github.com/strapi/strapi/issues/28709) |

**If "a tool to watch logs" is the single highest priority → take Trigger.dev** (its product *is* background-job logs/traces). **If "SQL like Knex" is the highest priority → take Ghost.** Backstage has the best pure stack match but **no clean code starter today** (only 2 doc GFIs, both comment-heavy) — see §4.

---

## Stack scorecard (verified in repo files, 25 Dec 2026)

✅ = verified in repo · ◐ = partial/indirect · ✗ = absent · `n/v` = not verified.
Match = 8 boxes: TS · React · Node · SQL builder · Docker · Logs · CI/CD · Cloud (half point for ◐).

| Project (★) | TS | React | Node | SQL query builder | Docker | Logs | CI/CD | Cloud | Licence | Match | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **[Ghost](https://github.com/TryGhost/Ghost)** 56.1k | ✅ | ✅ (admin, React 18) | ✅ Express | ✅ **Knex** + knex-migrator | ✅ `Dockerfile.production` | ◐ `@tryghost/logging` + Sentry — **no log UI** | ✅ 28 workflows | ✅ `@aws-sdk/client-s3` | MIT | **7.5/8** | **#1 — take** |
| **[Trigger.dev](https://github.com/triggerdotdev/trigger.dev)** 17.0k | ✅ | ✅ React 18 + Remix | ✅ + workers | ◐ **Prisma** + ClickHouse | ✅ `docker/docker-compose.yml` | ✅ run-log viewer + OTel logs + logger | ✅ 37 workflows | ✅ S3, ECR, KMS, STS | Apache-2.0 | **7.5/8** | **#2 — logs-first** |
| **[Strapi](https://github.com/strapi/strapi)** 73.7k | ✅ | ✅ admin, React 18.3.1 | ✅ Koa 2.16 | ✅ **Knex 3.3.0** | ◐ compose only (dev/test) | ◐ winston 3.10 | ✅ 32 workflows | ✅ S3 upload + SES providers | MIT (EE dirs separate) | **7/8** | **#3 — CLA** |
| **[Backstage](https://github.com/backstage/backstage)** 35.1k | ✅ | ✅ React 18 | ✅ Express | ✅ **Knex ^3.0.0** | ✅ `packages/backend/Dockerfile` | ◐ winston/OTel root logger | ✅ 55 workflows | ✅ S3, CodeCommit, RDS signer | Apache-2.0 | **7.5/8** | Watch — no clean code starter |
| **[Dokploy](https://github.com/Dokploy/dokploy)** 39.2k | ✅ | ✅ React 19 | ✅ + `apps/api` | ◐ **Drizzle** ORM | ✅ Docker-native | ✅ built-in log viewer + CloudWatch | ✅ 10 workflows | ✅ CloudWatch, Route53, SSM, S3 | Apache-2.0 (+`/proprietary`) | **7.5/8** | Watch — starts no verified-free issue yet |
| **[Logto](https://github.com/logto-io/logto)** 15.1k | ✅ | ✅ console, React 18 | ✅ Koa | ◐ **slonik** raw SQL + pg (no ORM) | ✅ | ◐ audit log + koa-logger | ✅ 14 workflows | ✅ S3, SES connector, App Insights | MPL-2.0 | **7/8** | Watch — fresh bugs, read threads |
| **[Unleash](https://github.com/Unleash/unleash)** 14.4k | ✅ | ✅ React 19 | ✅ Express | ✅ **Knex ^3.2.10** | ✅ | ◐ log4js + event/audit log | ✅ 23 workflows | ✗ no AWS dep (own SaaS only) | AGPL-3.0 + CLA | **6.5/8** | **Reject** — AGPL + CLA, no cloud, thin issue supply |
| **[Twenty](https://github.com/twentyhq/twenty)** 62.7k | ✅ | ✅ React 19 | ✅ NestJS | ◐ **TypeORM** | ✅ `packages/twenty-docker` | ◐ Nest logger, n/v UI | ✅ 60 workflows | ✅ S3, SES, Lambda, STS | n/v | **7.5/8** | Watch — huge, 0 open GFI |
| **[Langfuse](https://github.com/langfuse/langfuse)** 39.0k | ✅ | ✅ Next.js/React | ✅ worker | ◐ **Prisma + Kysely + ClickHouse** | ✅ | ✅ trace/log viewer (product) | ✅ 45 workflows | ✅ S3, Lambda, CloudWatch | MIT (exceptions) | **7.5/8** | Watch — staff-owned issues |
| **[Payload](https://github.com/payloadcms/payload)** 46.4k | ✅ | ✅ admin React | ✅ | ◐ **Drizzle** | ◐ examples/templates | ◐ pino | ✅ 27 workflows | ◐ Payload Cloud + S3 plugin | MIT | **6.5/8** | Watch |

*Stack evidence links are in the per-project sections below and in §5.*

---

## 1. Ghost — top pick (exact Knex + React + Node stack)

**Why it fits Avanish (Berkadia stack):** server-side is Node/Express + **Knex** SQL (his PostgreSQL/MySQL + Knex work), admin UI is React + TypeScript (React 18/19, TS), storage is AWS S3 (`@aws-sdk/client-s3`), CI is GitHub Actions, Docker is a first-class `Dockerfile.production`; logs are structured (`@tryghost/logging` factory) with Sentry + Knex tracing. The contributed patch for #34335 is literally *"knex-generated SQL leaks in a 422 error context"* — SQL error handling, validation, HTTP responses: Node + SQL + API, no React taxonomy needed for a first PR.

**Evidence (default branch `main`):**
- **Knex:** [`ghost/package.json`](https://github.com/TryGhost/Ghost/blob/main/ghost/package.json) → `"knex": "catalog:"`, `knex-migrator`, `better-sqlite3`, `mysql2`, `@tryghost/mongo-knex`; [`configure-knex.ts`](https://github.com/TryGhost/Ghost/blob/main/ghost/core/server/data/db/configure-knex.ts); [`raw-knex.js`](https://github.com/TryGhost/Ghost/blob/main/ghost/core/server/models/base/plugins/raw-knex.js).
- **React + TS:** [`clients/admin/package.json`](https://github.com/TryGhost/Ghost/blob/main/clients/admin/package.json) (`react`, `typescript`); TS also in `framework/foundation` and the admin client.
- **Node:** Express in `ghost/package.json`; Node **26.15.1** ([`.nvmrc`](https://github.com/TryGhost/Ghost/blob/main/.nvmrc)).
- **Docker / CI:** [`Dockerfile.production`](https://github.com/TryGhost/Ghost/blob/main/Dockerfile.production), `docker/ghost-dev/`, `docker/ghost-dev` compose; **28** workflows incl. [`ci.yml`](https://github.com/TryGhost/Ghost/blob/main/.github/workflows/ci.yml), `e2e-tests.yml`, `release.yml`, `docker-nightly.yml`.
- **Logs:** [`framework/foundation/src/logging/logger.ts`](https://github.com/TryGhost/Ghost/blob/main/framework/foundation/src/logging/logger.ts) (`@tryghost/logging`), [`sentry-knex-tracing-integration.js`](https://github.com/TryGhost/Ghost/blob/main/ghost/core/shared/sentry-knex-tracing-integration.js). **No built-in log-viewer UI** — honest ◐.
- **AWS:** `@aws-sdk/client-s3`, `@aws-sdk/s3-request-presigner` in `ghost/package.json`; S3 storage adapter.
- **Health:** 56.1k ★ · MIT ([`LICENSE`](https://github.com/TryGhost/Ghost/blob/main/LICENSE)) · commit 25 Dec 2026 · release feed 22 Dec 2026.

### Contribution opening (claim-checked 25 Dec 2026, ~20:35 IST)

| Issue | Verified state | Labels | Created | Effort | Why it fits |
|---|---|---|---|---|---|
| **[#34335 — Verbose Error Message Leaks SQL Query](https://github.com/TryGhost/Ghost/issues/34335)** | **OPEN · unassigned · 0 comments · no linked PR** (open or closed) | `needs:triage` | 21 Dec 2026 (upd 21 Dec) | **S–M** | Clear repro: `GET /ghost/api/content/posts/?filter=published_at:'abc'` → 422 `context` contains the compiled **knex** SQL + MySQL `ER_WRONG_VALUE`. Suggested fix: validate datetime inside the filter layer and return a generic `ValidationError` without raw SQL/driver text. Node/Express + Knex + API error handling. |
| **[#33737 — llms.txt: make the 20-page limit configurable (or raise it), and allow excluding pages](https://github.com/TryGhost/Ghost/issues/33737)** | **OPEN · unassigned · 0 comments · no linked PR** | `needs:triage` | 4 Dec 2026 (upd 4 Dec) | **S–M** | Owner says `PAGES_LIMIT = 20` in `ghost/core/frontend/services/llms/service.js` + `order: 'id asc'` hides newer pages. Config plumbing + tests; lower-risk than #34335. |

**Also clean (no PR / no comments) but weaker:** [#34371](https://github.com/TryGhost/Ghost/issues/34371) private/local CAs (rough report), [#34372](https://github.com/TryGhost/Ghost/issues/34372) CLI update (support-ish), [#34172](https://github.com/TryGhost/Ghost/issues/34172) Belarusian locale (translation). The labelled `good first issue` queue is effectively exhausted: [#23361](https://github.com/TryGhost/Ghost/issues/23361) is a 40-comment i18n mega-issue (maintainer says "feel free to open a PR" — only translation slices), [#24600](https://github.com/TryGhost/Ghost/issues/24600) has 11 comments with two would-be claimants; **0 clean code GFI**.

> **Ghost pattern to know:** fresh bugs get a linked PR within hours/days (checked: #34357→PR #34359, #34322→#34323, #34324→#34325, #34326→#34327, #34276→#34277, #33369→#33370, #32427→#32536, #32426→2 PRs, #32421→#32770, #32418→#32419, #34013→#34014, #33178→#34348). #34335 and #33737 are the exceptions that stayed free. **Move fast; comment first.**

**Claim-step:** comment on #34335 with a 3-line plan (repro + where to normalise the error + test) and ask if the team wants it via the public path (it is an info-disclosure report). Wait for a maintainer nod, then branch `fix/34335-…`.

### Onboarding
- **Setup:** read [`.github/CONTRIBUTING.md`](https://github.com/TryGhost/Ghost/blob/main/.github/CONTRIBUTING.md) → `docs/contributing/development-setup.md` → `docs/contributing/workflow.md`; Node 26.15.1 (`.nvmrc`); pnpm; run Ghost dev (Docker compose in `docker/ghost-dev` or host MySQL/SQLite); `nx` monorepo.
- **Commit/PR:** past-tense summary ≤80 chars + issue URL on line 2 (`fixes <url>`), optional release-note emoji; repo PR template; "closing an already open issue is our preferred workflow" (so an issue + PR is the norm).
- **CLA/DCO:** a **Contributor License Agreement clause** in CONTRIBUTING — "By contributing your code to Ghost you grant the Ghost Foundation a non-exclusive, irrevocable, worldwide, royalty-free, sublicensable…" licence, including proprietary/commercial. No click-through signing or DCO sign-off found. **Check with UCO Bank** (employer IP clause) before your first PR.
- **Tests:** `ghost/test/…`; run the package/unit suite for the touched path (CONTRIBUTING workflow).

### Risks
- Large monorepo (Ghost core + framework + clients) and Node 26; first local run takes time.
- #34335 is a **needs:triage security-ish report** — maintainers may prefer their own fix / private handling; if so, pivot to #33737.
- No log-viewer UI; "logs" = structured logger + Sentry only.
- Ghost's release/PR cadence is high — a free issue can disappear in a day.

---

## 2. Trigger.dev — runner-up, best "watch logs" project

**Why it fits:** the product is background jobs with a **built-in run-log viewer** (per-run logs, streams, OTel logs/metrics/traces), plus a structured logger and log redaction — the strongest match for "any tool to watch logs". Stack: TypeScript monorepo, React 18 + Remix dashboard, Node server + workers, Docker compose for the full local stack, 37 GitHub Actions workflows, and heavy AWS usage (S3, ECR, KMS, STS). **SQL is Prisma (Postgres) + ClickHouse SQL — not Knex** → partial on the one box the user named most specifically.

**Evidence (default branch `main`):**
- **SQL:** [`internal-packages/database/package.json`](https://github.com/triggerdotdev/trigger.dev/blob/main/internal-packages/database/package.json) → `prisma@6.14.0`, `@prisma/client@6.14.0`; `@clickhouse/client` in webapp/shared packages; `docker/docker-compose.yml` includes Postgres + ClickHouse + Redis + LocalStack/MinIO.
- **React/TS/Node:** [`apps/webapp/package.json`](https://github.com/triggerdotdev/trigger.dev/blob/main/apps/webapp/package.json) → `react@^18.2.0`, `@remix-run/react@2.17.5`, `@aws-sdk/client-s3`, `@aws-sdk/client-ecr`, `@aws-sdk/client-kms`, `@aws-sdk/client-sts`, OpenTelemetry logs/metrics/trace exporters; [`packages/core/package.json`](https://github.com/triggerdotdev/trigger.dev/blob/main/packages/core/package.json) → OTel SDK + `@opentelemetry/api-logs`.
- **Logs:** [`docs/logging.mdx`](https://github.com/triggerdotdev/trigger.dev/blob/main/docs/logging.mdx); [`apps/webapp/app/services/logger.server.ts`](https://github.com/triggerdotdev/trigger.dev/blob/main/apps/webapp/app/services/logger.server.ts); [`packages/core/src/logger.ts`](https://github.com/triggerdotdev/trigger.dev/blob/main/packages/core/src/logger.ts); run-log viewer in the webapp.
- **Docker/CI:** [`docker/docker-compose.yml`](https://github.com/triggerdotdev/trigger.dev/blob/main/docker/docker-compose.yml), `docker/Dockerfile`, `docker/services-compose.yml`; **37** workflows under `.github/workflows/`.
- **Health:** 17.0k ★ · Apache-2.0 ([`LICENSE`](https://github.com/triggerdotdev/trigger.dev/blob/main/LICENSE)) · commit 16 Dec 2026 · release feed 18 Dec 2026 · `.nvmrc` **v24.22.1** · `CONTRIBUTING.md` (pnpm; no CLA/DCO requirement found).

### Contribution opening (claim-checked 25 Dec 2026)

| Issue | Verified state | Created | Effort | What it is |
|---|---|---|---|---|
| **[#5207 — bug: Run metrics "Run success %" chart headline averages success and failure rates](https://github.com/triggerdotdev/trigger.dev/issues/5207)** | **OPEN · unassigned · 0 comments · no linked PR** | 17 Dec 2026 (upd 18 Dec) | **S–M** | "Average" headline is the mean of `completed` and `failed` lines, not a success rate (70 runs example: 68.6% tile vs 42.9 "Average"). Metrics/aggregation fix in the webapp — React + TS + SQL-adjacent. |
| **[#5214 — bug: Resolved and ignored errors never return to Unresolved without an error alert channel](https://github.com/triggerdotdev/trigger.dev/issues/5214)** | **OPEN · unassigned · 0 comments · no linked PR** | 17 Dec 2026 | **M** | Error-state transition logic works only when an alert channel exists. Backend/webapp bug; good "errors + state machine" practice. |

**Also seen clean in search, not fully claim-checked (read the thread before touching):** [#5215](https://github.com/triggerdotdev/trigger.dev/issues/5215) "Configure alerts" save fails silently; [#5240](https://github.com/triggerdotdev/trigger.dev/issues/5240) Vietnamese README (bounty-style, 0 comments). #5208 has 2 comments, no linked PR — read the comments. Many other Dec 17–18 bugs already have PRs (#5220→#5226, #5217→#5222/#5238, #5221→#5224, #5232→#5235/#5239, #5236→#5237, #5212→#5225, #5206→#5228, #5204→#5229) — this repo fills fast too.

**Claim-step:** comment on the issue with a repro + plan; Trigger.dev applies no starter labels, so a maintainer ack is the gate. No CLA/DCO step found.

### Onboarding
- Node **24.22.1** (`.nvmrc`), pnpm; read `CONTRIBUTING.md`.
- `pnpm run docker` brings up Postgres 5432, Redis 6379, LocalStack 4566, ClickHouse 8123, MinIO 9000/9005/9006 (+ webapp dev). Then `pnpm run dev --filter webapp`; tasks via `trigger dev`.
- Heavy local footprint (6+ containers) — Docker/K8s familiarity helps; budget a full evening for first setup.
- No CLA/DCO requirement found in CONTRIBUTING; Apache-2.0.

### Risks
- **No Knex** — Prisma + raw ClickHouse SQL; if the user wants Knex specifically this is the trade-off.
- The self-host stack is heavy (ClickHouse + MinIO + LocalStack + Redis + Postgres); first build is slow.
- Issue titles/labels are unlabelled and mostly filed with full repro; PR competition is high (see above).
- No explicit "good first issue" funnel; onboarding relies on GitHub issues + CONTRIBUTING.

---

## 3. Strapi — runner-up (Knex + React + winston), CLA friction

**Why it fits:** explicit **Knex 3.3.0** in the database package (his SQL query-builder comfort zone), React 18 admin, Node/Koa, TypeScript 5.9, winston logger, 32 GitHub Actions workflows, and official AWS S3 upload + SES email providers. 73.7k ★. Trade-offs: **CLA required**, Docker compose is dev/test only, and nearly every fresh bug already has a linked PR.

**Evidence (default branch `develop`):**
- **Knex:** [`packages/core/database/package.json`](https://github.com/strapi/strapi/blob/develop/packages/core/database/package.json) → `knex@3.3.0`; [`knex.ts`](https://github.com/strapi/strapi/blob/develop/packages/core/database/src/utils/knex.ts), `knex-log.ts`, `migrations/`.
- **React/TS/Node:** [`packages/core/admin/package.json`](https://github.com/strapi/strapi/blob/develop/packages/core/admin/package.json) → `react@18.3.1`, `typescript@5.9.3`; [`packages/core/strapi/package.json`](https://github.com/strapi/strapi/blob/develop/packages/core/strapi/package.json) → `koa@2.16.4`; root `typescript@5.9.3`.
- **Logs:** [`packages/utils/logger/package.json`](https://github.com/strapi/strapi/blob/develop/packages/utils/logger/package.json) → `winston@3.10.0`; core middlewares/startup logger. No log-viewer UI.
- **Docker/CI/cloud:** `docker-compose.dev.yml`, `docker-compose.test.yml` (no production Dockerfile in repo); **32** workflows; [S3 upload provider docs](https://github.com/strapi/strapi/blob/develop/docs/docs/packages/providers/upload-aws-s3/index.md) + [SES provider docs](https://github.com/strapi/strapi/blob/develop/docs/docs/packages/providers/email-amazon-ses/index.md).
- **Health:** 73.7k ★ · MIT CE + separate EE licence ([`LICENSE`](https://github.com/strapi/strapi/blob/develop/LICENSE)) · commit 24 Dec 2026 · release feed 23 Dec 2026 · `.nvmrc` **22** · Yarn.

### Contribution opening (claim-checked 25 Dec 2026)

| Issue | Verified state | Labels | Created | Effort | What it is |
|---|---|---|---|---|---|
| **[#28635 — MCP `update_<type>` replaces dynamic zones and component lists whole](https://github.com/strapi/strapi/issues/28635)** | **OPEN · unassigned · 0 comments · no linked PR** | `issue: bug`, `severity: medium`, `status: pending reproduction`, `version: 5` | 13 Nov 2026 (upd 21 Dec) | **M–L** | Writing back a document read earlier wipes/replaces dynamic zones & component lists. Content-API/MCP + document service — real data-model/DB work. |
| **[#28709 — Bulk Publishing error](https://github.com/strapi/strapi/issues/28709)** | **OPEN · unassigned · 0 comments · no linked PR** | `issue: bug`, `severity: medium`, `source: core:content-manager`, `status: pending reproduction`, `version: 4` | 18 Nov 2026 | **M** | v4 Content Manager bulk-publish failure; reproduction first. Weaker (v4, vague). |

**Read:** I opened 18 fresh Strapi issues; **16 already had linked PRs** (e.g. #29307→#29309, #29266→#29267, #29206→#29209, #29160→#29161, #29205→#29208, #29204→#29207, #29073→2 PRs, #28487→#28483, #28027→#28026, #28375→#28384, #29068→#29083, #28182→#28183, #28136→#28138, #27911→#26544, #29240→#29241, #29260→#29262). **No open `good first issue`** (label exists, 0 open). #28635 is the cleanest; #28709 second.

**Claim-step:** comment on #28635 with the failing case and proposed fix before coding; maintainers ask for reproduction on `pending reproduction` items.

### Onboarding
- Node 22 (`.nvmrc`), Yarn; read [`CONTRIBUTING.md`](https://github.com/strapi/strapi/blob/develop/CONTRIBUTING.md); `yarn setup` / `yarn build` / `yarn test:unit` (see repo scripts); heavy monorepo (admin + core + plugins).
- **CLA required** — [cla.strapi.io/strapi/strapi](https://cla.strapi.io/strapi/strapi); corporate contributions need a Corporate CLA → **bank-employer check mandatory**.
- Licence: MIT for CE; `ee/` directories under a separate Enterprise licence.

### Risks
- **CLA** + EE-licence mix = admin overhead for a bank employee.
- Most fresh bugs already claim a PR; issue #28635 is 6 weeks old with `pending reproduction`.
- Docker is compose-only in this repo (no prod Dockerfile).
- Huge monorepo; slow builds.

---

## 4. Backstage — best pure stack, but no clean code starter now

[Backstage](https://github.com/backstage/backstage) (35.1k ★, Apache-2.0, commit 25 Dec 2026) ticks **TS + React 18 + Node/Express + Knex ^3.0.0 + Docker + winston/OTel + 55 workflows + AWS (S3, CodeCommit, RDS signer)** = 7.5/8. Evidence: [`packages/backend-defaults/package.json`](https://github.com/backstage/backstage/blob/master/packages/backend-defaults/package.json) (`knex@^3.0.0`, `pg`, `mysql2`, `better-sqlite3`, `@aws-sdk/client-s3`, `@aws-sdk/client-codecommit`, `@aws-sdk/rds-signer`), [`packages/app/package.json`](https://github.com/backstage/backstage/blob/master/packages/app/package.json) (`react@^18.0.2`), [`WinstonLogger.ts`](https://github.com/backstage/backstage/blob/master/packages/backend-defaults/src/entrypoints/rootLogger/WinstonLogger.ts), [`packages/backend/Dockerfile`](https://github.com/backstage/backstage/blob/master/packages/backend/Dockerfile), root `knexfile.js`; Node 24.24.0 ([`.node-version`](https://github.com/backstage/backstage/blob/master/.node-version)), Yarn 4, **DCO sign-off** required, changesets.

**Verified starter state (25 Dec):** strict GFI query = **2** — [#13402](https://github.com/backstage/backstage/issues/13402) (Asciidoc TechDocs, **74 comments**, `priority:contrib-needed`) and [#31749](https://github.com/backstage/backstage/issues/31749) (adoption stories, 4 comments). Both doc-ish, not code. Older code GFIs from 22 Dec now have linked PRs / owners. Fresh unassigned issues exist (e.g. [#37435](https://github.com/backstage/backstage/issues/37435) BUI Feature-Flags tab, [#37349](https://github.com/backstage/backstage/issues/37349) tests for `createDistWorkspace`, [#37753](https://github.com/backstage/backstage/issues/37753) GitLab branch slash) but **I did not claim-check these** — read their threads before touching. Best alternative entry: open a small docs/test PR or pick a fresh unassigned issue after reading comments.

---

## 5. Watch / reject list (verified, not recommended now)

| Project | Why not (25 Dec 2026) |
|---|---|
| **Dokploy** (39.2k ★, Apache-2.0) | Best Docker/logs/cloud combo: React 19 + Next.js, TS, Node (`apps/api`, `apps/dokploy`), **Drizzle ORM**, built-in log viewer, AWS **CloudWatch Logs**, Route53, SSM, Secrets Manager, S3 (`packages/server/src/services/logs-and-metrics/providers/aws-cloudwatch.ts`, `utils/vault/aws.ts`). 444 open issues, mostly unassigned — but a first pass of fresh items showed 1–6 comments each (#6364 docs, 1 comment; #6464, #6460…), **no verified-free one yet**. **Revisit first** if Docker + logs matter more than Knex. |
| **Logto** (15.1k ★, MPL-2.0) | TS + React console + Koa + **slonik** (raw SQL builder) + pg + Docker + 14 workflows + `@aws-sdk/client-s3` + AWS SES connector + App Insights. Fresh 0-comment bugs exist: [#10420](https://github.com/logto-io/logto/issues/10420) phone-input country, [#10418](https://github.com/logto-io/logto/issues/10418) callback crash on `%`, plus [#10351](https://github.com/logto-io/logto/issues/10351) labelled `contribution-welcome` (QQ connector, 0 comments). **I did not claim-check these pages** — a good fallback if the top 3 are taken. |
| **Unleash** (14.4k ★) | Knex + React 19 + Node + Docker + 23 workflows, but **AGPL-3.0 + CLA**, no AWS/cloud dependency, logger is **log4js** (not pino/winston), only 17 open issues (mostly Copilot flag-completion). [#12843](https://github.com/Unleash/unleash/issues/12843) lodash→es-toolkit has 1 comment and no linked PR — read first. **Avoid for a bank employee.** |
| **Directus** (39.5k ★, BSL 1.1) | TS + Node + **Knex** + pino + 17 workflows + S3 driver + SESv2, Docker — but **Vue** admin (React ✗), and BSL licence. Drop on React/licence. |
| **Outline** (41.7k ★, BSL 1.1) | TS + React + Koa + **Sequelize** + pino/winston + S3/CloudFront + Docker + 13 workflows; BSL licence, ORM not Knex. Watch. |
| **Docmost** (22.7k ★) | TS + React 19 + NestJS/Fastify + **Kysely** + pino + S3 driver + Docker — but only **1 workflow** (weak CI/CD) and licence unverified. Watch. |
| **Medusa** (37.9k ★) | TS + React 19 admin + Express 5 + **MikroORM** (+ knex dep) + 46 workflows + AWS DynamoDB/S3; **no root Dockerfile found**, no GFI clean. Watch. |
| **Activepieces** (26.3k ★, MIT) | TS + React 19 + Fastify + **TypeORM** + Docker + 42 workflows + S3/Bedrock — but huge noisy issue tracker (piece requests / bounties); not assessed for clean issues. |
| **n8n / ToolJet / Directus-adjacent** | n8n is Vue frontend; ToolJet AGPL + wait-for-assignment; Formbricks/Documenso are Next.js + **Prisma** (not assessed further). |
| **Payload** / **Twenty** / **Langfuse** | Good stacks but no clean starter: Payload has no GFI label; Twenty 0 open GFI; Langfuse fresh issues are staff-assigned. Watch. |

---

## 6. Sources (fetched 25 Dec 2026)

- **Repo pages / feeds:** Ghost, Trigger.dev, Backstage, Strapi, Dokploy, Logto, Unleash, Twenty, Langfuse, Payload, Directus, Outline, Docmost, Activepieces, Medusa (`github.com/<repo>`, `commits.atom`, `releases.atom`).
- **Stack files (raw):** `TryGhost/Ghost` `package.json`, `ghost/package.json`, `clients/admin/package.json`, `framework/foundation/package.json`, `Dockerfile.production`, `LICENSE`, `.nvmrc`, `framework/foundation/src/logging/logger.ts`; `triggerdotdev/trigger.dev` `package.json`, `apps/webapp/package.json`, `internal-packages/database/package.json`, `packages/core/package.json`, `docs/logging.mdx`, `.nvmrc`, `LICENSE`; `strapi/strapi` `packages/core/database/package.json`, `packages/core/admin/package.json`, `packages/core/strapi/package.json`, `packages/utils/logger/package.json`, `LICENSE`; `backstage/backstage` `packages/backend-defaults/package.json`, `packages/app/package.json`, `packages/backend/package.json`, `LICENSE`; `Dokploy/dokploy` `apps/dokploy/package.json`, `packages/server/package.json`, `LICENSE.MD`; `logto-io/logto` `package.json`, `packages/core/package.json`, `packages/console/package.json`; `Unleash/unleash` `package.json`, `frontend/package.json`, `src/lib/logger.ts`, `contributing/CONTRIBUTING.md`.
- **Contributor docs read:** Ghost `.github/CONTRIBUTING.md`; Trigger.dev `CONTRIBUTING.md`; Strapi `CONTRIBUTING.md`; Backstage `CONTRIBUTING.md`; Logto `.github/CONTRIBUTING.md`; Unleash `contributing/CONTRIBUTING.md`; Dokploy `CONTRIBUTING.md`.
- **Issue pages claim-checked:** Ghost #34335, #33737, #34371, #34372, #34357, #34322, #34324, #34326, #34276, #33369, #32427, #32426, #32421, #32418, #34013, #33178, #34172, #33286, #33205, #33193, #32931, #32919, #32851, #32481, #24600, #23361; Strapi #29307, #29266, #29206, #29160, #29205, #29204, #29073, #28487, #28027, #28375, #29068, #28709, #28182, #28136, #27911, #29240, #29260, #29103, #28635; Trigger.dev #5220, #5217, #5221, #5232, #5236, #5212, #5207, #5206, #5204, #5208, #5214, #5240; Dokploy #6364; Unleash #12843.
- **Search queries used:** `repo:<r> is:issue is:open` (created desc) for Ghost, Strapi, Backstage, Logto, Trigger.dev, Dokploy + one 17-repo combined query; `is:issue is:open no:assignee -linked:pr label:"good first issue"` (all repos, then Backstage separately); `is:issue is:open label:"good first issue"` × 11 repos; `label:"help wanted"`/`contribution-welcome` spot checks. Search API stayed within 10/min; HTML issue reads not API-limited.

*Last updated: 25 Dec 2026 (IST). Recorded read-only; re-check before acting.*
