# Open Source Project Shortlist — Dec 2026

> **Claim-check correction (25 Dec 2026, 21:05 IST):** the "free" issues **Moto #10710**, **Spring Modulith #1048**, and **Ghost #33737** are now covered by open PRs — **#10497**, **#1641**, **#33815** respectively (the PRs mention the issue numbers in title/body; GitHub's "linked PR" UI did not show them). Do **not** take them. The earlier "clean" references below are historical. New scouts are finding replacement issues now.



**Verified:** 22 Dec 2026 (IST) · **For:** Avanish Kumar Gupta — Software Developer, UCO Bank DIT (Kolkata); ex-Berkadia (React/Node/TS, PostgreSQL/MongoDB/ES, AWS, Azure DevOps, Docker/K8s); Java/Spring Boot + Oracle/MySQL/PL-SQL; ~4–6 focused h/week.
**Companions:** [OPEN-PRS.md](OPEN-PRS.md) (your existing contributions) · [CONTRIBUTION-OS.md](CONTRIBUTION-OS.md) (how to run sprints/agents) · evidence in [`research/`](research/): [jvm-banking.md](research/jvm-banking.md) · [js-node.md](research/js-node.md) · [python-cloud.md](research/python-cloud.md).

> **Read this first:** you are **not** starting from zero. You have **4 merged external PRs** (Checkstyle ×3, Joplin ×1) and **6 open external PRs** (Rocket.Chat ×4, JSON Schema ×2). Sprint 0–1 are **revive-first**; this shortlist decides the **one new grow lane** after that.
> **Snapshot, not a promise.** Issue state/labels/assignee counts are from 22 Dec 2026. Re-verify an issue is open + unassigned + unclaimed before you comment — supply moves daily.

---

## 0. The 30-second answer

1. **S0–S1 (now): revive first.** Work the queue in [OPEN-PRS.md](OPEN-PRS.md) — Rocket.Chat #39643 (closest) → #39642/#39644/#39641; JSON Schema tour #210; JSON Schema website #2171. Your 6 open PRs are the only "unclaimed" work you already own.
2. **Starter-issue reality check (second pass, 22 Dec):** `open + unassigned` is **not** `free`. Most labelled "good first issues" are already claimed via linked PRs or "I'd like to work on this" comments. Testcontainers **#8797 has 5 open linked PRs**; Backstage **#35281 has a linked PR**; Checkstyle **#21417 has a merged linked PR + dozens of file claims**; top OpenSearch, Keycloak, Argo, Airflow, Kyverno and Micrometer picks are claimed too. Full evidence: [research/AVAILABILITY-CHECK.md](research/AVAILABILITY-CHECK.md). **Never take an issue without checking its thread.**
3. **Genuinely free right now** (verified OPEN · unassigned · no linked PR · no claim in comments):
   - **Moto [#10710](https://github.com/getmoto/moto/issues/10710)** — SQS FIFO deduplication forgets deleted messages; **0 comments**, created 11 Dec 2026; Python/AWS; S–M. Cleanest new-repo lead.
   - **Spring Modulith [#1048](https://github.com/spring-projects/spring-modulith/issues/1048)** — Maven-site docs integration; maintainer says "happily accept a contribution"; S–M; Java/Spring/events.
   - **Argo Workflows [#13610](https://github.com/argoproj/argo-workflows/issues/13610)** — multi-slice test refactor; claim one unclaimed file; Go/K8s; active maintainers.
   - **Airflow [#21900](https://github.com/apache/airflow/issues/21900) / [#46293](https://github.com/apache/airflow/issues/46293)** — maintainer asks for a proposal/PR; Python + K8s; heavy Breeze env.
   - **Warm Java (Checkstyle):** no clean GFI today — scan `approved` issues + comments, or review a PR. Don't use #21417.
4. **Project-first picks (best fit for you; watch for fresh issues):** Testcontainers Java, Backstage, Micrometer, OpenSearch, Keycloak (see §2.2) — and the long game Apache Fineract (§6). Their *labels* are the right pond; today's stocked fish are mostly taken. Set up notifications and re-run the Scout with the strict filter.
5. **Don't start now:** LocalStack (**archived 23 Mar 2026**), Spring Boot/OpenRewrite/SkyWalking/ShardingSphere/Calcite (0 open starter issues), any second new repo until the 6 open PRs are merged/closed/parked.

---

## 1. Your warm base — continue here first

| Project | Stack | Proof you already have | Live starter signal (22 Dec) | Role now |
|---|---|---|---|---|
| **[Rocket.Chat](https://github.com/RocketChat/Rocket.Chat)** | TS, React, Node, MongoDB | **4 open PRs** (#39641–#39644); forked repo; CLA signed on #39643 (2 Dec 2026) | **0** clean GFI after claim-check (7 raw; #26723 has **10 linked PRs**) | **Revive primary** — finish the 4 open PRs; don't add an issue |
| **[Checkstyle](https://github.com/checkstyle/checkstyle)** | Java, Maven | **3 merged PRs** (#18765, #18780, #19231) | No clean GFI: **#21417** is a mega-issue (92 comments, merged linked PR #22160, many file claims); 191 `approved` open, fresh ones checked were claimed | **Warm Java home** — scan `approved` + comments for an unclaimed item, or review a PR |
| **[Joplin](https://github.com/laurent22/joplin)** | TS/JS, React, Electron | **1 merged PR** (#14752) | 0 open GFI today (label exists; pulses happen) | Watch — pick up when a fresh starter appears |
| **[JSON Schema](https://github.com/json-schema-org)** (`tour`, `website`) | TS, MDX, docs | **2 open PRs** (#210, #2171); #210 mergeable clean, reviewer liked wording | docs/content, low-friction; no label treadmill | Finish the 2 PRs — one nudge only |

**Why this matters:** you already passed maintainer review in Checkstyle/Joplin and have live context in Rocket.Chat/JSON Schema. A new repo costs 10–20 h of ramp; these cost hours. **No new repo** until the queue is resolved (merged, closed, or parked with a note).

---

## 2. Grow lane — project fit vs. actually-free issues

### 2.1 Verified free today (22 Dec 2026)

| Project | Clean issue | Verification | Effort | Why it's a good fit |
|---|---|---|---|---|
| **Moto** · Python/AWS | [#10710 — SQS FIFO deduplication forgets deleted messages and ignores DeduplicationScope](https://github.com/getmoto/moto/issues/10710) | OPEN · unassigned · **0 comments** · no linked PR · created 11 Dec 2026 (unlabelled) | S–M | AWS semantics + pytest; light setup; issue is small and self-contained. Comment first to confirm a PR is welcome. |
| **Spring Modulith** · Java/Spring | [#1048 — Maven-site integration for generated docs](https://github.com/spring-projects/spring-modulith/issues/1048) | OPEN · unassigned · 2 comments · no linked PR · maintainer: "happily accept a contribution" | S–M | Spring + event externalisation (CQRS-adjacent); small repo; docs/Maven task. |
| **Argo Workflows** · Go/K8s | [#13610 — refactor test files to remove YAML-holding variables](https://github.com/argoproj/argo-workflows/issues/13610) | OPEN · unassigned · multi-slice issue; maintainers actively merge one-file PRs; claim an **unclaimed** slice | S per slice | K8s + Go; active review; many small independent PRs. |
| **Apache Airflow** · Python/K8s | [#21900 — reattach_on_restart when a worker dies](https://github.com/apache/airflow/issues/21900) · [#46293 — `config_path` as a KubernetesExecutor parameter](https://github.com/apache/airflow/issues/46293) | OPEN · unassigned · no linked PR · maintainer asks for a proposal / PR | M | Python + K8s orchestrator; expect a heavy Breeze dev env and a design conversation first. |
| **Checkstyle** · Java (warm) | No clean GFI today. 191 `approved` unclaimed/no-linked issues exist, but the fresh ones checked are comment-claimed. | Scan `open no:assignee -linked:pr label:approved`, read comments; or review a PR. **Don't use #21417.** | S–M | You already have 3 merged PRs here; maintainers respond. |

**If you want one decision:** try **Moto #10710** (pillar: Python/AWS) or **Spring Modulith #1048** (pillar: Java/Spring events) for a clean new-repo issue; or join **Argo #13610** if you want K8s/Go. Do this **after** the revive queue is handled.

### 2.2 Project-first picks — best long-term homes, but their labelled starter queues were saturated on 22 Dec

| Project | Stack / why it's yours | Raw starter signal (22 Dec) | After claim-check (22 Dec) | Onboarding / licence | Verdict |
|---|---|---|---|---|---|
| **[Testcontainers Java](https://github.com/testcontainers/testcontainers-java)** | Java, Docker, JDBC/R2DBC — your integration-test stack | **7** open GFI | #8797 → 5 linked PRs; #1537 → 2; #3066 → 4; #1167 → comment-claimed · **0 clean** | Gradle; `spotlessApply`; Docker; MIT; no CLA statement seen | **Watch** — best project fit; pick unlabelled issues via Scout; don't start with the noted GFIs |
| **[Backstage](https://github.com/backstage/backstage)** | TS, React, Node; platform engineering | **32** open GFI | Only 2 unclaimed: #13402 (Asciidoc TechDocs, 74 comments), #31749 (adoption stories, open to anyone) · code GFIs like #35281/#29655/#30740 have linked PRs | Node 24.15+/26.13+, Yarn 4, DCO, changesets; big monorepo | **Watch / docs now** — open adoption story; fresh code issues are claimed within days |
| **[Micrometer](https://github.com/micrometer-metrics/micrometer)** | Java; Datadog + CloudWatch + Spring Boot Actuator | **26** `help wanted` (no GFI) | 9 unclaimed via `-linked:pr`; 8 checked — all had a PR or claim comment (#575 is from 2018) · **0 clean** | JDK 11+, Gradle, DCO; registry tests need Docker | **Watch** — strong domain fit; set label notification |
| **[OpenSearch](https://github.com/opensearch-project/OpenSearch)** | Java/Lucene; ELK/ES depth | **69** open GFI | 8 unclaimed via `-linked:pr`; 5 checked all claimed in comments | Big Gradle build; DCO; sandbox for core | **Watch** — go for older unclaimed/ docs via maintainer conversation only after checking comments |
| **[OpenTelemetry Java Instrumentation](https://github.com/open-telemetry/opentelemetry-java-instrumentation)** | Java/Spring + OTel | 0 GFI; **10** `contribution welcome` | 4 unclaimed via `-linked:pr`; #14395/#14628/#10104 claimed/PR | Java 25 build; Gradle; bytecode/muzzle; Apache-2.0 | **Stretch** — after Java 25 env; watch |
| **[Keycloak](https://github.com/keycloak/keycloak)** | Java/Quarkus; banking identity | **6** open GFI (3 unassigned) | all 3 unassigned have linked PRs (#51110, #52402, 4× #41640) · **0 clean** | Maven, DCO, Spotless; large repo | **Watch** — good security lane, not a starter today |
| **[ToolJet](https://github.com/ToolJet/ToolJet)** | TS/React/Node; fintech plugins | 9 GFI + **23** up-for-grabs | #18233 (Razorpay), #18234 (Chargebee) comment-claimed; only #4672 has 0 comments (old S3 config feature) | Node/TS; **AGPL**; comment-and-wait assignment rule | **Watch** — AGPL check first; don't pile on claimed plugin issues |
| **[Grafana](https://github.com/grafana/grafana)** | React/TS + Go; observability | 15 GFI | 2 unclaimed (#59705, #73984) — both comment-claimed | **AGPL + CLA**; pnpm; huge repo | **Watch only** unless AGPL/CLA cleared |
| **[Storybook](https://github.com/storybookjs/storybook)** | React/TS DX | 4 GFI | 0 unclaimed | MIT; pnpm; Node 22 | Watch |
| **[AWS CDK](https://github.com/aws/aws-cdk)** | TS + AWS IaC | 42 GFI | 4 unclaimed, all old (2022–2024); comments not checked | heavy ~20 min build; Apache-2.0 | Watch |
| **[Kyverno](https://github.com/kyverno/kyverno)** | K8s policy; YAML-first | 11 GFI | 1 unclaimed (#19382) — 2 comment claimants | Apache-2.0; chainsaw | Watch |
| **[Joplin](https://github.com/laurent22/joplin) · [JSON Schema](https://github.com/json-schema-org)** | TS/JS, React, docs | 0 GFI / 2 open PRs | warm only | — | **Warm base** — finish existing PRs |

> **Bottom line:** treat "open GFI count" as *supply*, not *availability*. The winning move for a busy person is a **fresh, unclaimed issue** (created in the last 1–2 weeks), a **maintainer-blessed issue**, or a **multi-slice effort** like Argo #13610 — plus your existing PR queue. Full claim-check: [research/AVAILABILITY-CHECK.md](research/AVAILABILITY-CHECK.md).

### 2.3 If you're set on a big project anyway

- **Don't** comment on a claimed issue. Check the thread: linked PR → skip; "I'd like to work on this" → skip unless a maintainer says it is still open; a claim >2 weeks old with no PR → one polite "is this still being worked on?" is acceptable.
- Set up **label notifications** for `good first issue` on 1 primary repo (GitHub → Issues → Labels → Subscribe / Watch → Custom → Issues + label) and triage new arrivals within a day or two — that is how you win the unclaimed fresh ones.
- Take **unlabelled bugs** with a crisp repro (Moto #10710 is exactly that) after a maintainer nod.
- Or **create** a small issue/PR after reading `CONTRIBUTING.md` (e.g. docs/tests gaps) — but ask in an issue/discussion first.

---

## 3. Lane map — choose by the skill you want to grow

| Skill lane | Best-fit project | Clean move right now (after claim-check) | Notes |
|---|---|---|---|
| Java + Docker + DB tests | **Testcontainers Java** | None clean today — watch for fresh GFI | Raw GFIs are claimed; 11 unclaimed `help wanted` (some claimed in comments) |
| TS / React / Node · platform | **Backstage** | Contribute an **adoption story** to [#31749](https://github.com/backstage/backstage/issues/31749) (open to anyone, not code) or watch for fresh code GFI | 32 GFI are mostly claimed; #35281 has linked PR |
| Observability / Datadog / CloudWatch | **Micrometer** | Watch; all top-10 help-wanted checked are claimed | Datadog/CloudWatch/Spring overlap is 1:1 |
| Search / ELK / Elasticsearch depth | **OpenSearch** | Watch; checked unclaimed GFIs are claimed in comments | 69 GFI raw; most active ones taken |
| Identity / security / enterprise Java | **Keycloak** | Watch; 0 unclaimed GFI after `-linked:pr` | Heavy; good long-term |
| Python + AWS APIs | **Moto** | **[#10710](https://github.com/getmoto/moto/issues/10710)** — open, 0 comments, unassigned, fresh | Cleanest new-repo lead |
| Spring / events / CQRS-adjacent | **Spring Modulith** | **[#1048](https://github.com/spring-projects/spring-modulith/issues/1048)** — maintainer welcomes | Only 1 open `contributions welcome`; low supply |
| K8s / Go + React UI | **Argo Workflows** | Join **[#13610](https://github.com/argoproj/argo-workflows/issues/13610)** (claim an unclaimed slice) | Multi-slice; active review |
| K8s policy (YAML-first) | **Kyverno** | Watch; #19382 has 2 claimants | Fresh batch was taken |
| Python + K8s orchestration | **Apache Airflow** | [#21900](https://github.com/apache/airflow/issues/21900) / [#46293](https://github.com/apache/airflow/issues/46293) — propose | Heavy Breeze env; 21 unclaimed GFI after `-linked:pr` |
| TS + AWS IaC | **AWS CDK** | 4 unclaimed old GFI — read comments first | Heavy build |
| Java / Spring + OTel depth | **OTel Java** | Watch; 4 unclaimed `contribution welcome` but top ones claimed | Java 25 + Gradle; stretch |
| Java warm-up | **Checkstyle** | Scan `approved` + comments; or review a PR | 3 merged PRs; #21417 is not a starter |
| Core banking / mission | **Apache Fineract** | Jira only — see §6 | Long game |
| TS/React/Node · fintech plugins | **ToolJet** | Only #4672 is zero-comment (old); plugin issues claimed | AGPL; wait-for-assignment |

---

## 4. Watchlist — verified healthy, not now

| Project | Why not now | What would change the verdict |
|---|---|---|
| **Debezium / [dbz](https://github.com/debezium/dbz)** | 31 open GFI but **all top 10 assigned**; CDC → Kafka is exactly your CQRS/outbox interest | a fresh unassigned GFI; watch the dbz feed |
| **Spring Boot** | `status: first-timers-only` + `status: ideal-for-contribution` labels exist, **0 open** each | a labelled issue appears; follow release notes for regressions |
| **OpenRewrite** | 0 open GFI (recipe/test PRs are the real entry) | label watch; good Java-modernization play later |
| **Apache ShardingSphere** | 0 open GFI; SQL/sharding fit is strong (Oracle/MySQL) | next batch; release cadence slower |
| **Apache SkyWalking** | 0 open GFI | next batch |
| **Apache Calcite** | 0 `help wanted`; SQL parser/optimizer | maintenance cadence; watch |
| **Spring Framework / Quarkus** | `ideal-for-contribution`/GFI labels exist; live counts not checked (budget) | re-scan before relying |
| **Joplin / JSON Schema** | warm (merged PR / open PRs) but **0 open GFI** today | a fresh starter issue; finish open PRs first |
| **OpenTelemetry JS · SigNoz** | 1 open G1I each, assigned; frontend starters thin | wait for an unassigned one |
| **Argo CD** | 36 GFI; huge Go+React repo; #29031 unassigned (Aug) | if GitOps is the goal; argo-workflows has fresher supply |
| **AWS Lambda Powertools (Python)** | 2 GFI, both assigned | watch; MIT-0, Python/AWS |
| **OpenSearch Dashboards** | 82 GFI but **none created since 22 Dec 2025**; Kibana-like React UI | fresh starter batch |
| **SigNoz / OpenTelemetry collector-contrib** | collector: 11 GFI Go (3 unassigned) — good pure-observability step-up; SigNoz: all assigned | after Micrometer/OTel base |
| **Dapr, Trivy, Helm, KEDA** | healthy, some GFI; Go/K8s-only and narrower than Argo/Kyverno | if K8s lane becomes your main lane |
| **Mattermost, Directus** | G1I present but most easy issues assigned or stale; Vue/Go surfaces | fresh unassigned issues |
| **SigNoz, n8n, Twenty, Docmost, Outline, Plane, ESLint, Vitest, Playwright, Prisma, Payload, TanStack, Cal.com** | 0–1 open starter issues (assigned/none); Plane is thematic (scrum board) but no starter funnel | label watch only; don't force it |

---

## 5. Don't start now (verified negatives)

- **LocalStack** — repo is **archived/public archive since 23 Mar 2026** (read-only; now commercial). Do not attempt. *(Moto is the Python/AWS alternative.)*
- **Apache Fineract via GitHub issues** — `repo:apache/fineract is:issue is:open` returns **0**; all work is in Apache Jira. Not a "grab a GFI today" repo (see §6).
- **Axon Framework** — issue search returned HTTP 422 (tracker moved/disabled); CLA via cla-assistant. Unverified — don't plan on it.
- **Spring Boot / OpenRewrite / ShardingSphere / SkyWalking / Calcite / Camel / Kafka** — no usable open starter issues right now (0 GFI, or no starter labels; Kafka/Camel are Jira/mailing-list driven).
- **Flyway, DBeaver, Hibernate-adjacent tools** — 4 Flyway `s: pull request welcome` issues are 2019–2021 stale; DBeaver's 2 GFI are both assigned. Watch, don't start.
- **Cal.com** — 0 G1I, last commit 13 Nov 2026, release feed stale; **ESLint / Vitest / Playwright / Prisma / Payload / TanStack Query / Plane / Hoppscotch / Appsmith** — no usable open starter funnel discovered.
- **AGPL/CLA caution:** Grafana (AGPL + CLA), ToolJet (AGPL), Plane (AGPL). Not legal advice — read your employer's policy and the licence before contributing; prefer Apache-2.0/MIT/DCO repos while in a bank.

---

## 6. Domain / mission bets (banking & public sector)

| Project | Fit | Reality check | Verdict |
|---|---|---|---|
| **[Apache Fineract](https://github.com/apache/fineract)** | Core banking, Java 25, Spring Boot, MySQL/Postgres; 1.16.1 (29 Oct 2026); active | Work is in **Apache Jira** (GitHub issues = 0; Jira login can take a day or two; PR title `FINERACT-xxxx`; Java 25 + Postgres/Gradle; huge domain code) | **Long game.** Create Jira login now → watch [Fineract Jira dashboard](https://issues.apache.org/jira/secure/Dashboard.jspa?selectPageId=12335824) → docs/test ticket after first grow-lane PR. |
| **[Keycloak](https://github.com/keycloak/keycloak)** | Banking identity, SSO/OIDC/SAML; Java/Quarkus; 6 GFI | Large codebase; slow low-priority reviews | **Good grow-lane option** (see §2). |
| **[MOSIP](https://github.com/mosip)** | Public-sector digital identity (DPI), Java, MPL-2.0, active (`id-authentication`, `commons`) | Multi-repo; issues/labels not checked (budget) — unverified | Revisit after Keycloak; mission fit is high. |
| **[Mojaloop](https://github.com/mojaloop/central-ledger)** (`central-ledger`) | Payments interoperability, Node.js, Kafka, MySQL; 61★, active v21.0.7 | `good first issue`/`help wanted` labels exist but live counts not checked; not JVM | Interesting banking-domain Node play — verify before adding. |
| **[openMF/web-app](https://github.com/openMF/web-app)** | Mifos financial inclusion; TS/Angular; backend is Fineract | `openMF/mifosx` is dead (2019); web-app active but issues not checked | Start with Fineract, not Mifos. |

---

## 7. How this shortlist was built & how to refresh

**Method (22 Dec 2026):** three parallel research agents scanned ~65 projects: JVM/banking/data, JS/TS/React/Node, and Python/cloud/observability/K8s. For each: repo health (recent commits/releases, stars, licence), starter-label reality (labels vary — Spring uses `status: ideal-for-contribution`, Checkstyle uses `approved`/`good first issue`, etc.), **live open + unassigned issues**, onboarding friction, CLA/DCO, and fit to your stack. Raw detail + source links: [`research/jvm-banking.md`](research/jvm-banking.md), [`research/js-node.md`](research/js-node.md), [`research/python-cloud.md`](research/python-cloud.md). Lead audit of your public GitHub footprint: [`OPEN-PRS.md`](OPEN-PRS.md).
**Second pass (lead, 22 Dec):** re-opened the top starter issues and checked **linked PRs + comment claims** — most were already taken; see [`research/AVAILABILITY-CHECK.md`](research/AVAILABILITY-CHECK.md). The **"free today"** callouts in §2 reflect that second pass; the raw counts in §2.2 are supply indicators only.

**Caveats:** live counts are a point-in-time snapshot; some newer labels/counts were not checked (marked `not checked` / `n/v` in the research files); effort sizes are estimates unless the repo labels them; licences/CLA statements were read from CONTRIBUTING where fetched — verify on the repo before you invest. `updated_at` can be a bot bump — check `created` too.

**Weekly refresh (15 min, or give this to the Scout agent):**

```text
You are oss-scout. Read OpenSource/PROJECT-SHORTLIST.md, OpenSource/CONTRIBUTION-OS.md, OpenSource/board.json, and OpenSource/research/AVAILABILITY-CHECK.md.
Today is <date>. Re-scan ONLY my primary grow repo <owner/repo> and backup <owner/repo> (plus warm lanes only if I still have an open PR there).
Use GitHub issue search: repo:<owner/repo> is:issue is:open no:assignee -linked:pr label:"<starter label>" sort=created.
Then OPEN each candidate page: reject if there is any linked PR (open or recently merged) OR a claim comment ("I'd like to work", "I'm on it") without a maintainer go-ahead.
Prefer: created in the last 14 days, comments:0–1, or a maintainer explicitly says "welcome / go ahead". Also look for fresh unlabelled bugs with a crisp repro (comment first to confirm).
Return ≤5 candidate cards with a dated verification line (state, assignees, linked PRs, comment claim check) + rejected list. Read-only — never comment or claim.
```

Also watch: [goodfirstissue.dev](https://goodfirstissue.dev/), [up-for-grabs.net](https://up-for-grabs.net/), [CNCF Contributors](https://contribute.cncf.io/contributors/), and each repo's label filter. Prefer *fresh* issues (created in the last ~90 days) over 2019–2022 threads.

---

## 8. Sources (key links; full source lists are in the research files)

- **Grow-lane candidates:** [Testcontainers](https://github.com/testcontainers/testcontainers-java) · [Backstage](https://github.com/backstage/backstage) · [Micrometer](https://github.com/micrometer-metrics/micrometer) · [OpenSearch](https://github.com/opensearch-project/OpenSearch) · [Keycloak](https://github.com/keycloak/keycloak) · [Argo Workflows](https://github.com/argoproj/argo-workflows) · [Kyverno](https://github.com/kyverno/kyverno) · [Airflow](https://github.com/apache/airflow) · [Moto](https://github.com/getmoto/moto) · [AWS CDK](https://github.com/aws/aws-cdk)
- **Warm base:** [Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) · [Checkstyle](https://github.com/checkstyle/checkstyle) · [Joplin](https://github.com/laurent22/joplin) · [JSON Schema tour](https://github.com/json-schema-org/tour) · [JSON Schema website](https://github.com/json-schema-org/website)
- **Contributor docs read:** [Testcontainers contributing](https://github.com/testcontainers/testcontainers-java/blob/main/docs/contributing.md) · [Backstage CONTRIBUTING](https://github.com/backstage/backstage/blob/master/CONTRIBUTING.md) · [OpenSearch CONTRIBUTING](https://github.com/opensearch-project/OpenSearch/blob/main/CONTRIBUTING.md) · [Keycloak CONTRIBUTING](https://github.com/keycloak/keycloak/blob/main/CONTRIBUTING.md) · [Micrometer CONTRIBUTING](https://github.com/micrometer-metrics/micrometer/blob/main/CONTRIBUTING.md) · [Rocket.Chat CONTRIBUTING](https://github.com/RocketChat/Rocket.Chat/blob/develop/.github/CONTRIBUTING.md) · [Fineract CONTRIBUTING](https://github.com/apache/fineract/blob/develop/CONTRIBUTING.md)

*Last updated: 22 Dec 2026.*
