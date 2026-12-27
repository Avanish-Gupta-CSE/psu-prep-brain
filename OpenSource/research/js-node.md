# Open-Source Contribution Research — JS / TS / React / Node slice

> **Lead's second-pass note (22 Dec 2026):** the issue counts and "best first PR" picks below are from the first research pass (open + unassigned). A follow-up claim check found many of those issues already claimed by **linked PRs or comment threads**. Do **not** act on a specific issue below without checking [`AVAILABILITY-CHECK.md`](AVAILABILITY-CHECK.md); the corrected, availability-aware shortlist is [`PROJECT-SHORTLIST.md`](../PROJECT-SHORTLIST.md) §2.


**Verified:** 22 Dec 2026 (IST) · **Owner:** researcher-js (shared task `task-2`)
**Scope:** current, contribution-friendly OSS projects in the JS/TS/React/Node slice for Avanish Kumar Gupta — 26, Software Developer @ UCO Bank (Kolkata), ex-Berkadia (React 18/19, Node, Express, TS, PostgreSQL, MongoDB, Elasticsearch, AWS, Azure DevOps, Docker, K8s); ~4–6 h/week; wants long-term ownership + AI-agent/scrum-board energy.
**Method (all 22 Dec 2026):** unauthenticated GitHub Search API (`is:issue is:open`, label/repo filters, `assignees`/dates), GitHub issue-search HTML counts (`totalCount`), individual issue pages (title/state re-check), repo pages (stars, licence), `releases.atom` + `commits/{branch}.atom`, raw `CONTRIBUTING.md` / `.nvmrc` / `package.json` / `LICENSE`. No comments posted, no issues claimed. **No core API calls used beyond the shared budget**; issue reads were via search HTML + issue pages.

**Legend:** **Tier A** = live starter issues + strong fit now · **Tier B** = good fit, wait or watch · **Tier C** = deprioritised now. Effort: **S** < 2 h · **M** 2–6 h · **L** > 6 h (my estimate for someone new to the repo, not the maintainers').

---

## Summary table — all assessed (25)

| # | Project | Stack | Why-fit (short) | Open starter signal (22 Dec) | Last commit / latest release | Tier |
|---|---|---|---|---|---|---|
| 1 | [Backstage](https://github.com/backstage/backstage) | TS, React, Node, Yarn 4 | Dev portal/platform; maps to Azure DevOps + K8s + Docker background | **32** open `good first issue`; several `priority:contrib-needed`, unassigned ones present | 22 Dec / v1.58.0 (15 Dec) | **A** |
| 2 | [Grafana](https://github.com/grafana/grafana) | TS/React + Go | Observability; Datadog + ELK experience transfers | **15** open G1I; `effort/small` labels; 4 unassigned in recent view | 22 Dec / 13.4.1 (22 Dec) | **A** |
| 3 | [Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) | TS, React, Node, MongoDB | Stack match; **already forked** | **7** open G1I; 6 seen, all unassigned | 22 Dec / 9.1.2 (22 Dec) | **A** |
| 4 | [ToolJet](https://github.com/ToolJet/ToolJet) | TS, React, Node | Data-source plugins reuse DB/API integration skills | **9** G1I + **23** `up-for-grabs`; fresh Oct-2026 plugin tasks unassigned | 22 Dec / v4.0.16-lts (18 Dec) | **A** |
| 5 | [Storybook](https://github.com/storybookjs/storybook) | TS, React, Node | React 18/19 UI craft + frontend DX | **4** open G1I, all unassigned | 22 Dec / v11.1.0 (22 Dec) | **A** |
| 6 | [Mattermost](https://github.com/mattermost/mattermost) | TS/React webapp + Go server | Chat product; Go needed for most server tasks | **11** G1I + **32** `Difficulty/1:Easy`; most easy issues assigned | 22 Dec / v12.2.1 (17 Dec) | B |
| 7 | [SigNoz](https://github.com/SigNoz/signoz) | TS/React + Go | OTel-native observability | 7 G1I but **1 unassigned** (Go); 3 unassigned `help wanted` | 22 Dec / v0.156.0 (17 Dec) | B |
| 8 | [OpenTelemetry JS](https://github.com/open-telemetry/opentelemetry-js) | TS, Node | Most direct observability/OTel fit | **1** open G1I (assigned); `help wanted` label exists | 18 Dec / v3.2.0, v2.12.2 (16 Dec) | B |
| 9 | [Joplin](https://github.com/laurent22/joplin) | TS/JS, React Native, Node | **Already forked**; privacy note app | **0** open G1I (label exists) | 22 Dec / v3.7.27 (20 Dec) | B |
| 10 | [n8n](https://github.com/n8n-io/n8n) | TS, Node (Vue frontend) | AI-agent workflow automation; huge momentum | **0** open G1I; `Help Wanted` label exists, 0 open | 22 Dec / n8n@3.8.0 (22 Dec) | B |
| 11 | [Twenty](https://github.com/twentyhq/twenty) | TS, React, NestJS, Postgres | CRM; modern full-TS stack; "AI" positioning | **0** open G1I (label exists) | 22 Dec / v2.74.0 (18 Dec) | B |
| 12 | [Directus](https://github.com/directus/directus) | TS, Node, Vue | Headless CMS/backend | 1 G1I (assigned) + **4 unassigned `Help Wanted`** | 21 Dec / v12.8.0 (21 Dec) | B |
| 13 | [Appsmith](https://github.com/appsmithorg/appsmith) | TS, React, Node | Internal tools; strong community label set | **3** G1I, all assigned; 0 `Help Wanted` | 22 Dec / v2.8.3 (18 Dec) | C |
| 14 | [Hoppscotch](https://github.com/hoppscotch/hoppscotch) | Vue, TS, Node | API dev tool (Vue frontend) | **2** G1I; 1 unassigned, created 2020 | 27 Nov / 2026.11.1 (30 Nov) | C |
| 15 | [ESLint](https://github.com/eslint/eslint) | JS/TS | Lint internals; deep JS | **0** G1I; 1 `help wanted` (assigned) | 22 Dec / v10.17.0 (11 Dec) | C |
| 16 | [Vitest](https://github.com/vitest-dev/vitest) | TS, Vite | Test runner internals | **0** open G1I; 0 `help wanted` | 22 Dec / v5.2.0-beta.3 (16 Dec) | C |
| 17 | [Playwright](https://github.com/microsoft/playwright) | TS | Browser testing | **No starter labels found** | 22 Dec / v1.66.1 (18 Dec) | C |
| 18 | [TanStack Query](https://github.com/TanStack/query) | TS | React data fetching | **0** open G1I; 0 `help wanted` | 18 Dec / v6.0.0-rc.7 (21 Dec) | C |
| 19 | [Prisma](https://github.com/prisma/prisma) | TS | ORM internals | **No G1I label**; `discussion/community-help-wanted` only | 22 Dec / v8 dev builds | C |
| 20 | [Payload](https://github.com/payloadcms/payload) | TS, React, Node | Full-stack Next.js CMS | **No G1I/help-wanted labels**; `created-by: Contributor` | 19 Dec / v4 beta, v3.97.0 | C |
| 21 | [Cal.com](https://github.com/calcom/cal.com) | Next.js, TS | Scheduling; fintech-adjacent | **0** open G1I (HTML count) | **13 Nov** / release feed stale (v6.2.0, 1 Mar) | C |
| 22 | [Outline](https://github.com/outline/outline) | TS, Node, React | Wiki/knowledge base | **0** G1I; 0 `help wanted` | 22 Dec / v1.14.1 (22 Dec) | C |
| 23 | [Docmost](https://github.com/docmost/docmost) | TS, React, Node | Wiki/collab docs | **0** G1I (label exists); 0 `help wanted` | 21 Dec / v0.98.2 (19 Dec) | C |
| 24 | [Plane](https://github.com/makeplane/plane) | TS/React + Python | Project/scrum board (thematic match!) | **No starter label**; 0 G1I | 22 Dec / v1.5.3 (21 Dec) | C |
| 25 | [Docusaurus](https://github.com/facebook/docusaurus) | TS, React | Docs sites | **1** open G1I; `difficulty: starter` label exists | 22 Dec / 3.10.2 (10 Jul) | C |

*Short-listed but not deep-dived (dropped to keep focus):* **TanStack Table** (0 open G1I surfaced, label set not verified) and **React Hook Form** (not assessed; no live starter signal checked). Both are healthy repos, just no starter funnel found in the time-box.

---

## Top 5 (Tier A) — ranked

### 1. Backstage — best overall bet
- **What:** Spotify's open framework for internal developer portals — React frontend + Node backend + plugin ecosystem (catalog, scaffolder, TechDocs, search).
- **Why Avanish:** the platform-engineering surface he already touches (Azure DevOps, Docker, K8s, AWS EKS, Node/React/TS). A scaffolder/catalog issue puts React + Node + TS in one PR; his "personal scrum board" could later be prototyped as a Backstage plugin.
- **Health (22 Dec 2026):** 35.1k ★, Apache-2.0, last commit 22 Dec 2026, v1.58.0 (15 Dec), 32 open `good first issue`; `priority:contrib-needed` marks the queue maintainers want help on.
- **Onboarding:** Yarn 4.18.1 workspaces; **Node `^24.15.0 || ^26.13.0`** (`.node-version` 24.24.0); changesets required when a published package changes; **DCO sign-off** required (no CLA); read `CONTRIBUTING.md` first. AI use is allowed but the guide warns to validate LLM claims.
- **Risks:** large monorepo learning curve; popular G1Is get claimed fast (many already assigned); some are `needs:triage` — confirm a maintainer wants it before starting.
- **Best first contribution:** **#35281** (focused Scaffolder UI bug, M). **Links:** [repo](https://github.com/backstage/backstage) · [CONTRIBUTING](https://github.com/backstage/backstage/blob/master/CONTRIBUTING.md) · [G1I board](https://github.com/backstage/backstage/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) · [docs](https://backstage.io/docs/getting-started/)

| Issue | Labels | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#35281 Scaffolder BUI theme EntityPicker: onBlur re-commits display label as entityRef…](https://github.com/backstage/backstage/issues/35281) | `good first issue`, `type:bug`, `priority:contrib-needed`, `area:scaffolder` | 8 Dec 2026 (24 Aug 2026) | **M** — React/TS form bug + test + changeset | Backstage UI/design-system patterns, RTL tests |
| [#29655 🚀 Feature: Make glossary more usable](https://github.com/backstage/backstage/issues/29655) | `good first issue`, `area:documentation`, `type:suggestion`, `no stale` | 12 Dec 2026 (17 Apr 2025) | **S/M** — docs page + small site UI | Docs-as-product, TechDocs site structure |
| [#30740 TechdocsPicker does not account for entities using backstage.io/techdocs-entity](https://github.com/backstage/backstage/issues/30740) | `good first issue`, `type:bug`, `area:techdocs` | 17 Nov 2026 (4 Aug 2025) | **M** — entity resolution + tests | Catalog ↔ TechDocs entity model |
| [#20955 🚀 Feature: Use the Catalog presentation API](https://github.com/backstage/backstage/issues/20955) | `good first issue`, `priority:contrib-needed`, `area:catalog` | 10 Dec 2026 (3 Nov 2023) | **M/L** — API adoption across catalog UI | Catalog API contracts, larger refactors |

*All four verified **open** with `assignees: []` in the 22 Dec 2026 search pull; titles re-checked on issue pages.*

### 2. Grafana — observability domain, curated small issues
- **What:** the observability platform (metrics, logs, traces, profiles) — React/TS frontend (panels, Explore, query editors) + a large Go backend.
- **Why Avanish:** Datadog + Elasticsearch/ELK + AWS experience is exactly the mental model; frontend is React/TS with real accessibility, query-editor and panel work; his SQL/DB background helps on data-source paths.
- **Health:** 78.7k ★, AGPL-3.0, last commit 22 Dec 2026; 13.4.1/13.3.4/13.2.9 shipped 22 Dec; **15 open G1I** — issues carry `effort/small` and `good first issue`, so scoping is easier than most.
- **Onboarding:** `pnpm@12.29.0`; Node `>= 22 <27` (`.nvmrc` = v26.13.0); **CLA must be signed** (CLA Assistant blocks the PR until signed); AGPL-3.0.
- **Risks:** huge repo and slow first build; many G1Is are Go/backend; AGPL + CLA may need an employer check; high issue noise (automated triage).
- **Best first contribution:** **#110677** (small, React flamegraph UI). **Links:** [repo](https://github.com/grafana/grafana) · [CONTRIBUTING](https://github.com/grafana/grafana/blob/main/CONTRIBUTING.md) · [CLA](https://grafana.com/docs/grafana/latest/developers/cla/) · [G1I board](https://github.com/grafana/grafana/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)

| Issue | Labels | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#110677 Pyroscope/flamegraph: Move "other" out of the TOP table and explain it better](https://github.com/grafana/grafana/issues/110677) | `good first issue`, `kind/enhancement`, `area/panel/flame-graph` | 22 Dec 2026 (5 Sep 2025) | **S** — React panel copy/table tweak | Flamegraph UI, profiling UX |
| [#116074 Alerting: Manually Set labels are not present in namespace when notification message is interpolated](https://github.com/grafana/grafana/issues/116074) | `good first issue`, `type/bug`, `area/alerting`, `area/backend` | 4 Dec 2026 (9 Jan 2026) | **M** — Go backend + template logic | Alerting notification templating |
| [#74382 Prometheus: PromLink component tests are flaky](https://github.com/grafana/grafana/issues/74382) | `good first issue`, `help wanted`, `effort/small`, `prio/low` | 30 Nov 2026 (5 Sep 2023) | **S** — test stabilisation | Jest/RTL + Prometheus query UX |
| [#67028 Screen reader announces incorrect info (Query editor, WCAG 3.1.6)](https://github.com/grafana/grafana/issues/67028) | `good first issue`, `effort/small`, `type/accessibility`, `area/query-editor`, `wcag-level/A` | 24 Nov 2026 (21 Apr 2023) | **S** — a11y fix + test | Accessibility, query editor internals |

*All four: **open**, `assignees: []` on 22 Dec 2026.* (A fifth recent G1I, #139794, is assigned to `Damiox` — excluded.)

### 3. Rocket.Chat — exact stack match + existing fork
- **What:** open-source team chat / omnichannel (Slack alternative) — Node/TS server (Meteor legacy + NestJS), React frontend, MongoDB.
- **Why Avanish:** Node + Express + MongoDB + React + TS is literally his Berkadia/SDES stack; he **already forked** the repo, so continuity is free; Docker/K8s familiarity helps the dev env.
- **Health:** 46.7k ★; **MIT** for everything except `ee/` dirs (separate licence; GitHub shows NOASSERTION); commits on 22 Dec, 9.1.2 on 22 Dec; **7 open G1I**.
- **Onboarding:** Yarn 4.18.1; Node `>=22.22.3 <23 || >=24.15.0 <25`; `docs/getting-started.md` in repo; **CLA via cla-assistant required**; handbook describes PR-title conventions; dev env needs MongoDB (Docker recommended).
- **Risks:** starter board is **old** (created 2015–2022) with 18–80 comments; some may be stale or half-done — read the full thread; Meteor dev env is heavy; only 7 G1I.
- **Best first contribution:** **#26723** (small UI/CSS wrap fix). **Links:** [repo](https://github.com/RocketChat/Rocket.Chat) · [CONTRIBUTING](https://github.com/RocketChat/Rocket.Chat/blob/develop/.github/CONTRIBUTING.md) · [getting started](https://github.com/RocketChat/Rocket.Chat/blob/develop/docs/getting-started.md) · [G1I board](https://github.com/RocketChat/Rocket.Chat/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)

| Issue | Labels | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#26723 Omnichannel transfer comment is not wrapped to multiple lines](https://github.com/RocketChat/Rocket.Chat/issues/26723) | `good first issue`, `area: ui/ux`, `hacktoberfest` | 19 Dec 2026 (29 Aug 2022) | **S** — CSS/layout in one component | React UI/CSS, review conventions |
| [#909 Settings for confirmation for using @all notification on messages](https://github.com/RocketChat/Rocket.Chat/issues/909) | `good first issue`, `area: ui/ux`, `type: improvement`, `gsoc-project`, `triaged` | 19 Dec 2026 (26 Sep 2015) | **M** — setting + UI + server behaviour | Settings plumbing (client ↔ server) |
| [#23977 Private message unread count 0 for normal user](https://github.com/RocketChat/Rocket.Chat/issues/23977) | `good first issue`, `hacktoberfest` | 3 Dec 2026 (17 Dec 2021) | **M** — subscription/unread logic | Room subscription model, MongoDB queries |
| [#2839 Prompt to disable offline email notifications when mobile push is enabled](https://github.com/RocketChat/Rocket.Chat/issues/2839) | `good first issue`, `type: improvement`, `triaged` | 11 Dec 2026 (11 Apr 2016) | **S/M** — notification preference UX | Notification settings, React forms |

*All four: **open**, `assignees: []` on 22 Dec 2026.*

### 4. ToolJet — freshest, most self-contained Node/TS tasks
- **What:** open-source low-code platform for internal tools / AI app generation — React/TS frontend, Node backend, connector/plugin marketplace.
- **Why Avanish:** marketplace plugin tasks are self-contained **Node/TS integrations** against external APIs — reuses his DB/API portfolio (Oracle, MySQL, PostgreSQL, MongoDB, Elasticsearch, AWS SES, REST). Razorpay / Chargebee / Paddle plugins add a fintech flavour.
- **Health:** 41.4k ★, AGPL-3.0, commits 22 Dec, v4.0.16-lts (18 Dec) + v3.21.105-lts (22 Dec); **9 G1I + 23 `up-for-grabs`**; the plugin tasks were opened 5 Oct 2026 and are unassigned.
- **Onboarding:** Node 22.23.4 + npm 10.9.9 (pinned); **CONTRIBUTING says: comment on the issue and wait for a maintainer to assign you before starting**; GitHub Flow PRs; no CLA found (contributions under AGPL-3.0).
- **Risks:** the "wait for assignment" gate delays the start; plugin tasks are M (~4–8 h with tests/docs); maintainer bandwidth can be slow; AGPL-3.0.
- **Best first contribution:** **#18233** Razorpay plugin (or #18236 Resend if you prefer email APIs). **Links:** [repo](https://github.com/ToolJet/ToolJet) · [CONTRIBUTING](https://github.com/ToolJet/ToolJet/blob/main/CONTRIBUTING.md) · [up-for-grabs](https://github.com/ToolJet/ToolJet/issues?q=is%3Aissue+is%3Aopen+label%3Aup-for-grabs)

| Issue | Labels | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#18236 [Marketplace] Add Resend plugin](https://github.com/ToolJet/ToolJet/issues/18236) | `up-for-grabs`, `marketplace`, `community contribution`, `hacktoberfest` | 24 Nov 2026 (5 Oct 2026) | **M** — new Node/TS data-source plugin + docs/tests | Plugin SDK, API auth, test harness |
| [#18233 [Marketplace] Add Razorpay plugin](https://github.com/ToolJet/ToolJet/issues/18233) | `up-for-grabs`, `marketplace`, `community contribution`, `hacktoberfest` | 19 Oct 2026 (5 Oct 2026) | **M** — plugin + operations/tests | Payments API patterns, ToolJet queries |
| [#18229 [Marketplace] Add Meilisearch plugin](https://github.com/ToolJet/ToolJet/issues/18229) | `up-for-grabs`, `marketplace`, `community contribution`, `hacktoberfest` | 15 Oct 2026 (5 Oct 2026) | **M** — search-index operations | Search API integration, Node SDK |
| [#18234 [Marketplace] Add Chargebee plugin](https://github.com/ToolJet/ToolJet/issues/18234) | `up-for-grabs`, `marketplace`, `community contribution`, `hacktoberfest` | 21 Oct 2026 (5 Oct 2026) | **M** — billing/subscription operations | Billing API modelling, plugin tests |

*All four: **open** on 22 Dec 2026, unassigned at time of the pull (search output); re-check assignee before commenting — other contributors may have claimed since.*

### 5. Storybook — pure React/TS frontend craft
- **What:** the industry-standard workshop for building, documenting and testing UI components in isolation; React/TS monorepo.
- **Why Avanish:** React 18/19 component work + TS; useful for a portfolio piece (docs addon, blocks, CLI) and a personal scrum-board UI shown in Storybook; strong "developer experience" credential.
- **Health:** 92.1k ★, MIT, v11.1.0 (22 Dec), commits 22 Dec; **4 open G1I, all unassigned**.
- **Onboarding:** pnpm 10.34.9, Node from `.nvmrc` 22.22.3; no CLA/DCO found in `CONTRIBUTING.md`; **AI disclosure rule:** a real person must open issues/PRs, AI-assisted PRs must disclose the tool, fully AI-generated issues/PRs are closed after 3 days.
- **Risks:** G1Is are old (created 2021–2024) though updated recently; monorepo build/type-check is heavy; 4 starters is thin; some need framework-specific knowledge (web-components, docs blocks).
- **Best first contribution:** **#22195** (docs addon behaviour, M). **Links:** [repo](https://github.com/storybookjs/storybook) · [CONTRIBUTING](https://github.com/storybookjs/storybook/blob/main/CONTRIBUTING.md) · [contribute docs](https://storybook.js.org/docs/contribute) · [G1I board](https://github.com/storybookjs/storybook/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)

| Issue | Labels | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#22195 Disable `forceInitialArgs` in autodocs so all stories are fully interactive](https://github.com/storybookjs/storybook/issues/22195) | `good first issue`, `feature request`, `addon: docs` | 11 Dec 2026 (21 Apr 2023) | **M** — docs addon arg handling + tests | Storybook addon API, story args |
| [#15946 build-storybook watch mode not working](https://github.com/storybookjs/storybook/issues/15946) | `good first issue`, `help wanted`, `bug`, `cli`, `has workaround`, `triage:reviewed` | 23 Oct 2026 (30 Aug 2021) | **M/L** — CLI/watch build pipeline | Core CLI, builder lifecycle |
| [#25704 web-components project type does not produce a runnable build](https://github.com/storybookjs/storybook/issues/25704) | `good first issue`, `help wanted`, `bug`, `web-components`, `sev:S3` | 20 Oct 2026 (22 Jan 2024) | **M/L** — framework-specific builder fix | Web-components builder, framework presets |
| [#22490 Upgrade `Primary`, `Title`, `Subtitle` and `Stories` blocks to the new v7 blocks API](https://github.com/storybookjs/storybook/issues/22490) | `good first issue`, `feature request` | 2 Sep 2026 (10 May 2023) | **M** — docs blocks migration | MDX/blocks API, docs internals |

*All four: **open**, `assignees: []` on 22 Dec 2026.*

---

## Best first PR for Avanish

**Pick: [Backstage #35281](https://github.com/backstage/backstage/issues/35281)** — *Scaffolder BUI theme EntityPicker: onBlur re-commits display label as entityRef*.

**Why it wins:** created 24 Aug 2026 (recent), updated 8 Dec 2026, **open and unassigned**, carries `good first issue` + `priority:contrib-needed` (maintainers explicitly want it), and is a contained React/TS bug with an obvious repro — the right size (M) for a 4–6 h/week first PR. It also teaches the Backstage workflow (Yarn 4 workspaces, scoped tests, changeset, DCO sign-off) in a repo where the next 2–3 contributions are easy to find.

**How to run it (≈1 week at 4–6 h):**
1. Comment on the issue with your plan; read the 11 comments + any linked PRs before writing code.
2. Set up Node 24 + Yarn 4; run the tests for the Scaffolder/Backstage-UI package you touch.
3. Fix the `onBlur` behaviour, add a regression test, add a changeset, sign your commits (`Signed-off-by`).
4. Open the PR with the template; expect a few review rounds (ping after ~4 days if quiet).

**Runners-up if the claim slips:** ToolJet **#18233** (Razorpay plugin — most "build from scratch" + fintech), Rocket.Chat **#26723** (smallest CSS/ship-fast win), Grafana **#110677** (small React UI). All verified open/unassigned on 22 Dec 2026.

---

## Next assessed — Tier B / C one-liners

- **Mattermost (B)** — 39.9k ★, licence NOASSERTION (check `LICENSE`); 11 G1I + 32 `Difficulty/1:Easy`; React/TS webapp but Go for server — **most easy issues are assigned** and old; Node 24.11.1. Pick only if you want a Go+React product; swap in for Storybook if you prefer chat-scale.
- **SigNoz (B)** — 32.9k ★, OTel-native observability; only **1 unassigned G1I** (Go/SQL store), plus 3 unassigned `help wanted` (#2224 alert webhook, #6425 Grafana-dashboard import, #3487 MySQL engine); frontend React/TS but no free frontend starters now. Great domain, thin funnel — watch it.
- **OpenTelemetry JS (B)** — 3.6k ★, Apache-2.0, npm workspaces; closest to his Datadog/ELK world, but **1 open G1I** (already assigned) → set a label watch, contribute docs/instrumentation packages later. Strong long-term play, not a starter today.
- **Joplin (B)** — 57.8k ★, MIT, v3.7.27; he already forked it; **0 open G1I right now** (label exists) → turn on notifications; JS/TS + React Native + Node; periodic G1I waves make it a good "second" project.
- **n8n (B)** — 215k ★, fair-code (NOASSERTION); huge momentum + AI-agent workflows, but **0 open G1I / 0 open Help Wanted**; frontend Vue, not React. Watch, or build a community node/plugin instead.
- **Twenty (B)** — 62.6k ★, CRM, TS/React/NestJS/Postgres; 0 open G1I; label exists — watch.
- **Directus (B)** — 39.1k ★; 4 unassigned `Help Wanted` (permissions `_in` dynamic-variable bug, RTL Studio styling, package memory, Kurdish localisation) + 1 assigned G1I; backend TS/Node (Studio is Vue).
- **ESLint (C)** — 27.8k ★, MIT; 0 G1I, 1 `help wanted` assigned; great if he wants lint/compiler internals — no starter funnel now.
- **Vitest (C)** — 17.7k ★, MIT; 0 open G1I/help-wanted; watch for release-cycle starter batches.
- **Hoppscotch (C)** — 81.2k ★, MIT; 2 G1I (1 unassigned but created 2020), Vue frontend; last commit 27 Nov.
- **Appsmith (C)** — 41.4k ★, Apache-2.0; 3 G1I all assigned, 0 Help Wanted; wait for the next batch.
- **Docmost (C)** — 22.7k ★, AGPL-3.0; 0 G1I now; small, friendly docs editor codebase — watch.
- **Outline (C)** — 41.7k ★; 0 G1I/help-wanted; watch.
- **Plane (C)** — 64.5k ★, AGPL-3.0; **project/scrum board** (thematic match for his personal board) but no starter label and 0 G1I; Python backend.
- **Docusaurus (C)** — 67.0k ★, MIT; 1 open G1I (count only, not inspected); docs tooling, lower fit.
- **Payload (C)** — 46.4k ★, MIT; no G1I label; full-stack TS/React + plugin ecosystem (good for building own plugins, not labelled starters).
- **Prisma (C)** — 47.9k ★, Apache-2.0; no G1I; heavy ORM/engine internals — watch.
- **Playwright (C)** — 103.1k ★, Apache-2.0; no starter labels found — not a starter-friendly funnel.
- **TanStack Query (C)** — 50.8k ★, MIT; 0 G1I open; watch; v6 RC churn is a risk for a first PR.
- **Cal.com (C)** — 51.0k ★, MIT; 0 G1I found; last commit **13 Nov 2026** (slowest in set) and the releases feed is stale (v6.2.0, 1 Mar 2026) — deprioritise.
- **TanStack Table / React Hook Form (not assessed)** — healthy, but no live starter signal checked; ignored for now.

---

## Caveats / unverified

- **Snapshot, not a guarantee.** Open/assignee state was true in the 22 Dec 2026 pulls; claim state can change within hours. Re-check the issue page before commenting.
- **Counts:** repo stars/dates/licences from GitHub HTML + `releases.atom` / `commits/{branch}.atom` on 22 Dec 2026 (approx; counts move). "Open G1I" counts come from GitHub issue-search HTML `totalCount` for `is:issue is:open label:"good first issue"` on 22 Dec 2026. Search-API result *subsets* (top 40 by updated) were used for the issue tables; one Rocket.Chat G1I (#7734) and several Grafana G1Is exist beyond the rows shown.
- **Unverified / failed calls:** Cal.com's emoji label (`✅ good first issue`) and Docusaurus's `difficulty: starter` label returned GitHub Search API `Validation Failed`; Cal.com's G1I count was read via HTML (0), Docusaurus's via HTML (1, not inspected). TanStack Table and React Hook Form were not checked at all. Storybook's release feed showed `v11.2.0-alpha.0` and `v11.1.0` on the same day; I quote `v11.1.0`.
- **Effort sizes are my estimates**, not maintainer labels (except where the repo itself has `effort/small`).
- **`updated_at` can be a bot bump.** I show `created` alongside `updated` so 2015–2022 issues are visible as old; Rocket.Chat in particular is an old starter backlog that may need a maintainer "is this still valid?" comment.
- **Licences:** GitHub shows `NOASSERTION` for Rocket.Chat (MIT except `ee/`), Joplin (MIT), Mattermost, SigNoz, Outline, Directus, Twenty, n8n (fair-code) — I only read raw LICENSE text for Rocket.Chat and Joplin (MIT) plus the top-5 CONTRIBUTINGs; verify the rest before relying on them. Grafana (AGPL-3.0) and ToolJet (AGPL-3.0) may need an employer/legal check.
- **"Why-fit"** is my judgement from Avanish's CV context supplied by the Lead (Berkadia stack, UCO Bank role), not from an interview.
- Stars/activity for Cal.com's release feed look inconsistent (last release 1 Mar 2026 vs commit 13 Nov 2026) — flagged, not resolved.

---

## Sources (fetched 22 Dec 2026)

**Repo pages / feeds (stars, licence, last commit, releases):** [Backstage](https://github.com/backstage/backstage) · [Grafana](https://github.com/grafana/grafana) · [Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) · [ToolJet](https://github.com/ToolJet/ToolJet) · [Storybook](https://github.com/storybookjs/storybook) · [Mattermost](https://github.com/mattermost/mattermost) · [SigNoz](https://github.com/SigNoz/signoz) · [OpenTelemetry JS](https://github.com/open-telemetry/opentelemetry-js) · [Joplin](https://github.com/laurent22/joplin) · [n8n](https://github.com/n8n-io/n8n) · [Twenty](https://github.com/twentyhq/twenty) · [Directus](https://github.com/directus/directus) · [Appsmith](https://github.com/appsmithorg/appsmith) · [Hoppscotch](https://github.com/hoppscotch/hoppscotch) · [ESLint](https://github.com/eslint/eslint) · [Vitest](https://github.com/vitest-dev/vitest) · [Playwright](https://github.com/microsoft/playwright) · [TanStack Query](https://github.com/TanStack/query) · [Prisma](https://github.com/prisma/prisma) · [Payload](https://github.com/payloadcms/payload) · [Cal.com](https://github.com/calcom/cal.com) · [Outline](https://github.com/outline/outline) · [Docmost](https://github.com/docmost/docmost) · [Plane](https://github.com/makeplane/plane) · [Docusaurus](https://github.com/facebook/docusaurus) (+ `releases.atom`, `commits/{branch}.atom` for each)

**Contributor docs / toolchain read raw:** [Backstage CONTRIBUTING](https://github.com/backstage/backstage/blob/master/CONTRIBUTING.md) · [Grafana CONTRIBUTING](https://github.com/grafana/grafana/blob/main/CONTRIBUTING.md) · [Grafana CLA](https://grafana.com/docs/grafana/latest/developers/cla/) · [Rocket.Chat CONTRIBUTING](https://github.com/RocketChat/Rocket.Chat/blob/develop/.github/CONTRIBUTING.md) · [Rocket.Chat CLA](https://cla-assistant.io/RocketChat/Rocket.Chat) · [ToolJet CONTRIBUTING](https://github.com/ToolJet/ToolJet/blob/main/CONTRIBUTING.md) · [Storybook CONTRIBUTING](https://github.com/storybookjs/storybook/blob/main/CONTRIBUTING.md) · [Storybook contribute docs](https://storybook.js.org/docs/contribute) · `package.json`, `.nvmrc` / `.node-version`, `LICENSE` for the top 5 (raw.githubusercontent.com)

**Issue-search queries used (GitHub Search API, `is:issue is:open`):**
- `label:"good first issue"` batched over: OTel JS + Joplin + SigNoz + n8n + Twenty; Backstage + Rocket.Chat + Mattermost + Grafana + ToolJet; Appsmith + Plane + Docmost + Outline + ESLint; Vitest + Playwright + TanStack Query + Prisma + Directus; Payload + Cal.com + Storybook + Hoppscotch + Docusaurus.
- `label:"help wanted"` over OTel JS/Joplin/n8n/Twenty/Plane; SigNoz/Docmost/Outline/TanStack Query; Cal.com/Vitest/ESLint/Directus/n8n.
- `label:"Difficulty/1:Easy"` (Mattermost = 32), `label:"up-for-grabs"` (ToolJet = 23), plus `label:"help wanted"` on Appsmith (= 0).
- Issue-search HTML counts: `https://github.com/{repo}/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22` for all 25 repos.

**Issue pages re-checked (state + full title):** #35281, #29655, #30740, #20955, #13402 (Backstage); #110677, #116074, #74382, #67028, #139794 (Grafana); #26723, #909, #23977, #2839, #2938 (Rocket.Chat); #18236, #18233, #18229, #18234, #18232 (ToolJet); #22195, #15946, #25704, #22490 (Storybook).
