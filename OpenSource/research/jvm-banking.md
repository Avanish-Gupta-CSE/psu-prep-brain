# JVM, Banking & Event-Driven — Open-Source Contribution Research

> **Lead's second-pass note (22 Dec 2026):** the issue counts and "best first PR" picks below are from the first research pass (open + unassigned). A follow-up claim check found many of those issues already claimed by **linked PRs or comment threads**. Do **not** act on a specific issue below without checking [`AVAILABILITY-CHECK.md`](AVAILABILITY-CHECK.md); the corrected, availability-aware shortlist is [`PROJECT-SHORTLIST.md`](../PROJECT-SHORTLIST.md) §2.


**Verified:** 22 Dec 2026 (IST) · **Researcher:** researcher-jvm · **Scope:** JVM/Java/Spring, banking & public-sector, databases, CQRS/event-driven.

**Profile used:** Avanish Kumar Gupta — 26; Software Developer, UCO Bank (JMGS-I, Kolkata; joined Sept 2026); ex-Berkadia 26 months (React/Node/TS, PostgreSQL, MongoDB, Elasticsearch, AWS, Azure DevOps, Docker, K8s); earlier Spring Boot/JPA. Skills: Java, Spring Boot, JSP/J2EE, Oracle SQL/MySQL/PL-SQL, Docker/K8s, ELK, Datadog, AWS (SES/S3/EKS). GitHub `Avanish-Gupta-CSE` (forks: checkstyle, joplin, Rocket.Chat, JSON-Schema-Test-Suite). Time budget ~4–6 h/week. Goal: long-term, skill-sharpening OSS.

**Method (22 Dec 2026, ~16:15–17:05 UTC).**
- **Health:** public repo pages + `commits.atom` / `releases.atom` → stars, licence, last commit, latest release.
- **Labels:** each repo's `/labels` pages (all pages). "Starter signal" = labels that actually exist in that repo, never assumed.
- **Live issues:** GitHub Issue Search API, `is:issue is:open` + label, `sort=updated`; `total_count` + top rows kept. All rows below were **OPEN** when checked.
- **Onboarding:** `CONTRIBUTING*` read from `raw.githubusercontent.com`; DCO/CLA read from those files.
- **Budget caveat:** shared unauthenticated GitHub API was nearly exhausted by other agents. No repo-metadata REST calls; several repos were assessed from labels/docs only (live count marked **not checked**). Effort S/M/L is my estimate, not a maintainer label.

**Tier key:** **A** = verified live starter issues + stack/domain fit → start here · **B** = good fit but entry friction / no open starter issues · **C** = weaker fit or no usable starter signal.

## TL;DR — Top 5 (Tier A)

1. **testcontainers/testcontainers-java** — best entry; Docker/JDBC/Spring Boot fit; 7 open `good first issue`, all unassigned.
2. **opensearch-project/OpenSearch** — his Elasticsearch/ELK experience transfers; 69 open `good first issue`, several from Nov–Dec 2026.
3. **debezium/debezium** (issues live in **debezium/dbz**) — DB change-data-capture → Kafka; CQRS/outbox-adjacent; 31 open GFI, but the top ones are already assigned.
4. **keycloak/keycloak** — enterprise identity/auth (banking-relevant), Java; 6 open GFI (3 unassigned).
5. **micrometer-metrics/micrometer** — observability (Datadog, CloudWatch, Spring Boot); 26 open `help wanted`, top 10 unassigned; no GFI label.

**Biggest mission fit, not a quick first PR:** **Apache Fineract** (core banking, Java 25, Spring Boot, MySQL/Postgres) — work is tracked in **Apache Jira**, not GitHub issues; `repo:apache/fineract is:issue is:open` returns **0**. Strategic Tier B+ bet.

**Fastest confidence-builder:** **Checkstyle** — already forked; 1 open `good first issue` (#21417, unassigned, updated today) plus a progressive "good second…fifth issue" ladder.

## Summary table — all assessed projects

| Project (★) | Stack | Why-fit (short) | Starter signal (labels · live open count) | Activity (last commit · latest release) | Tier |
|---|---|---|---|---|---|
| [testcontainers-java](https://github.com/testcontainers/testcontainers-java) (8.8k) | Java, JUnit, Docker | JDBC/DB/R2DBC + Docker; Spring Boot test stack | `good first issue` · **7** open; `help wanted` | 19 Dec 2026 · 2.0.5 (20 Apr 2026 feed) | **A** |
| [OpenSearch](https://github.com/opensearch-project/OpenSearch) (14.2k) | Java, Lucene, Gradle | Elasticsearch/ELK work, AWS; search & analytics | `good first issue` · **69** open; `help wanted`, `low hanging fruit` | 21 Dec 2026 · 2.19.9 (16 Dec) | **A** |
| [Debezium](https://github.com/debezium/debezium) (13.4k) | Java, Kafka Connect, Maven | DB → event streams; Oracle/MySQL/PL-SQL + outbox/CQRS | `good first issue` · **31** open in [debezium/dbz](https://github.com/debezium/dbz) (top 10 assigned) | 22 Dec 2026 · 3.8.0.Final (17 Dec) | **A** |
| [Keycloak](https://github.com/keycloak/keycloak) (38.5k) | Java, Quarkus | banking identity/auth; enterprise Java | `good first issue` · **6** open (3 unassigned); `help wanted` | 22 Dec 2026 · 26.8.4 (21 Dec) | **A** |
| [Micrometer](https://github.com/micrometer-metrics/micrometer) (4.9k) | Java, Gradle | Datadog + CloudWatch + Spring Boot Actuator | `help wanted` · **26** open (top 10 unassigned); no GFI label | 21 Dec 2026 · 1.18.1 (17 Dec) | **A** |
| [Apache Fineract](https://github.com/apache/fineract) (2.7k) | Java 25, Spring Boot, MySQL/Postgres | core banking; best mission fit for a bank employee | `help wanted` label exists; **0 GitHub issues open → Jira** (verified) | 22 Dec 2026 · 1.16.1 (29 Oct) | **B+** |
| [Checkstyle](https://github.com/checkstyle/checkstyle) (9.7k) | Java, Maven | already forked; lint rules; quickest first PR | `good first issue` · **1** open; ladder `good 2nd…5th issue` | 22 Dec 2026 · 14.5.0 (29 Nov) | **B** |
| [Spring Modulith](https://github.com/spring-projects/spring-modulith) (1.2k) | Java, Spring | modular monolith + event externalization (CQRS-adjacent) | `meta: contributions welcome` · **1** open; `meta: first timers only` · 0 | 27 Nov 2026 · 2.2 GA (20 Nov) | **B** |
| [Spring Boot](https://github.com/spring-projects/spring-boot) (82k) | Java, Spring | core stack | labels `status: first-timers-only`, `status: ideal-for-contribution` · **0** open each | 21 Dec 2026 · 4.2.1 (18 Dec) | **B** |
| [Spring Framework](https://github.com/spring-projects/spring-framework) (60.4k) | Java | core Spring; `status: ideal-for-contribution` exists | live count **not checked** | 18 Dec 2026 · 7.1.1 (17 Dec) | **B–** |
| [OpenRewrite](https://github.com/openrewrite/rewrite) (4.0k) | Java, Maven/Gradle | automated migrations; recipe + test PRs | `good first issue` · **0** open (verified) | 22 Dec 2026 · 8.140.0 (22 Dec) | **B–** |
| [Axon Framework](https://github.com/AxonFramework/AxonFramework) (3.6k) | Java, CQRS/ES | pure CQRS / event-sourcing fit | `Ideal for Contribution` label exists; issue search **HTTP 422** → tracker moved/disabled (unverified) | 21 Dec 2026 · 5.4.3 (8 Dec) | **B–** |
| [Apache ShardingSphere](https://github.com/apache/shardingsphere) (20.9k) | Java, SQL proxy | sharding/SQL; Oracle/MySQL depth | `good first issue` (+ amateur/pro) · **0** open (verified) | 20 Dec 2026 · 5.5.3 (28 Feb) | **B–** |
| [Quarkus](https://github.com/quarkusio/quarkus) (16.1k) | Java, Maven/Gradle | fast Java framework; Keycloak base | `good first issue`, `help wanted` exist · live count **not checked** | 22 Dec 2026 · 4.0.2.1 (16 Dec) | **B–** |
| [Liquibase](https://github.com/liquibase/liquibase) (5.7k) | Java | DB migrations (his DB/SQL world) | `good first issue` · **2** open (1 unassigned, 1 assigned); `newContributors` | 21 Dec 2026 · nightly feed only (licence not parsed) | **B–** |
| [DBeaver](https://github.com/dbeaver/dbeaver) (52.8k) | Java, SWT | DB tooling | `good first issue` · **2** open, **both assigned**; `xd:easy` | 22 Dec 2026 · 26.3.0.1 (21 Dec) | **B–** |
| [Flyway](https://github.com/flyway/flyway) (10.3k) | Java | DB migrations | `s: pull request welcome` · **4** open, all created 2019–2021 (stale) | 16 Dec 2026 · 13.15.0 (16 Dec) | **B–** |
| [Apache Camel](https://github.com/apache/camel) (6.5k) | Java | integration/EIP | **no starter labels** among 54 verified | 22 Dec 2026 · 4.24.0 (28 Nov) | **C** |
| [Apache Kafka](https://github.com/apache/kafka) (34.6k) | Java/Scala | event streaming; huge | only `small` label; no starter label; Jira-driven (unverified) | 22 Dec 2026 · feed 3.9.3-rc1 | **C** |
| [Apache SkyWalking](https://github.com/apache/skywalking) (25.1k) | Java | APM/observability (Datadog-adjacent) | `good first issue` · **0** open (verified) | 22 Dec 2026 · 11.1.0 (6 Nov) | **C** |
| [Apache Calcite](https://github.com/apache/calcite) (5.2k) | Java, SQL | SQL parser/optimizer; PL/SQL depth | `help wanted` · **0** open (verified) | 22 Dec 2026 · 1.42.0 (31 May) | **C** |
| [MOSIP](https://github.com/mosip) — [id-authentication](https://github.com/mosip/id-authentication) (23★) / [commons](https://github.com/mosip/commons) (21★) | Java, MPL-2.0 | public-sector digital identity (DPI) | labels/issues **not checked**; 81 / 67 open issues | pushed 17 / 21 Dec 2026 | **B–** |
| [Mojaloop](https://github.com/mojaloop/central-ledger) — `central-ledger` (61★) | Node.js (**not JVM**) | payments interoperability | `good first issue`, `help wanted` exist · live count **not checked** | 22 Dec 2026 · v21.0.7 (18 Dec) | **C** |
| [Mifos](https://github.com/openMF) — [web-app](https://github.com/openMF/web-app) (411★) | TypeScript/Angular (backend is Fineract) | financial inclusion | not checked; `openMF/mifosx` is **deprecated** (last commit 2019-02-04) | web-app pushed 22 Dec 2026 | **C** |

---

## Tier A — ranked Top 5

### 1. Testcontainers Java — `testcontainers/testcontainers-java` · ★8,806 · MIT
**What:** Java library that runs disposable Docker containers for tests (JDBC, R2DBC, MongoDB, Kafka, LocalStack…); the engine behind Spring Boot's Testcontainers support.
**Why Avanish:** he already wrote integration tests against PostgreSQL/MySQL/MongoDB with Docker; same stack (Java, JUnit, Docker, JDBC) and real library code, not exam prep. Small modules → low context cost; issue scoping is clear.
**Health (22 Dec 2026):** last commit 19 Dec 2026; release feed 2.0.5 (20 Apr 2026 — feed lags commits); 8.8k★. Labels `good first issue`, `help wanted`, `hacktoberfest`; **7 open GFI, all unassigned**.
**Onboarding:** [`CONTRIBUTING.md`](https://github.com/testcontainers/testcontainers-java/blob/main/CONTRIBUTING.md) → [`docs/contributing.md`](https://github.com/testcontainers/testcontainers-java/blob/main/docs/contributing.md): Gradle wrapper, `./gradlew spotlessApply` (needs Node.js), `./gradlew check`; open an issue/discussion first; Docker daemon for module tests. CLA/DCO: not stated in docs read (unverified).
**Risks:** several GFIs are 2019–2024 vintage with 10–18 comment threads — read before coding; some carry `resolution/acknowledged` / `somedaymaybe`. Docker module tests can be slow; JDBC/R2DBC knowledge needed.
**Best first:** #8797 (R2DBC URL helper) or #1537 (Hikari `data-source-properties`); #1167 is a docs warm-up.

| Issue — all **OPEN**, **unassigned** | Label(s) | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#8797](https://github.com/testcontainers/testcontainers-java/issues/8797) Add `getR2dbcUrl` helper method to `JdbcDatabaseContainer` | good first issue · modules/r2dbc · type/enhancement | 23 Sep 2026 (23 Jun 2024) | S–M | R2DBC URL mapping, public API design, JUnit tests |
| [#1537](https://github.com/testcontainers/testcontainers-java/issues/1537) Support `hikari.data-source-properties` in `ContainerDatabaseDriver` | good first issue · modules/jdbc · type/feature · resolution/acknowledged | 2 Dec 2026 (9 Jun 2019) | M | JDBC driver properties, HikariCP, config plumbing |
| [#1167](https://github.com/testcontainers/testcontainers-java/issues/1167) Consolidate code snippets from the docs and `/examples` folder | good first issue · help wanted · type/docs · type/housekeeping | 7 Oct 2026 (20 Jan 2019) | S–M | Docs build, examples, repo conventions |
| [#3066](https://github.com/testcontainers/testcontainers-java/issues/3066) Support init scripts for `MongoDBContainer` without customising `WaitStrategy` | good first issue · modules/mongodb · type/feature | 11 Aug 2026 (1 Aug 2020) | M | MongoDB container internals, wait strategies |

### 2. OpenSearch — `opensearch-project/OpenSearch` · ★14,179 · Apache-2.0
**What:** open-source search & analytics engine (Java/Lucene), the Elasticsearch alternative; he used Elasticsearch/ELK and Datadog at Berkadia, so relevance/search/aggregation concepts transfer directly.
**Why Avanish:** deepest existing overlap after Spring (ES + ELK + AWS + DBs). Breadth of `good first issue` is the best of any candidate (69 open); several are docs/sandbox items that ease him into a big codebase.
**Health:** last commit 21 Dec 2026; 2.19.9 (16 Dec 2026); 14.2k★. Labels `good first issue`, `help wanted`, `low hanging fruit`; **69 open GFI** (top 10 inspected: 7 unassigned).
**Onboarding:** [`CONTRIBUTING.md`](https://github.com/opensearch-project/OpenSearch/blob/main/CONTRIBUTING.md): Gradle build, **DCO sign-off required** (`git commit -s`), `@opensearch.api`/`@opensearch.internal` conventions, sandbox for core changes. No CLA.
**Risks:** big Gradle build + Lucene learning curve; some GFIs are flaky-test/docs items; core changes require sandbox + design discussion; review can take weeks. Comment early to avoid duplicate work.
**Best first:** #23819 (recent, small feature) or #22918 (docs, zero comments); #23777 is a real bug with a crisp repro.

| Issue — all **OPEN**, **unassigned** | Label(s) | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#23819](https://github.com/opensearch-project/OpenSearch/issues/23819) Expose Lucene's CJK width char filter and Japanese small-kana (sutegana) filters | good first issue · Search:Relevance | 3 Dec 2026 (2 Dec 2026) | M | Lucene analysis chain, analyzers, mapping |
| [#23777](https://github.com/opensearch-project/OpenSearch/issues/23777) [BUG] Descending sort on a wildcard field returns ascending order (3.10.0) | good first issue · Search | 2 Dec 2026 (30 Nov 2026) | M | query execution, sort, wildcard field data |
| [#22919](https://github.com/opensearch-project/OpenSearch/issues/22919) Support per-query `target_partitions` override in analytics PPL/SQL | good first issue · enhancement · Search | 19 Sep 2026 (2 Sep 2026) | M/L | analytics plugin, PPL/SQL, pluggable data format |
| [#22918](https://github.com/opensearch-project/OpenSearch/issues/22918) [DOCS] Add getting-started guide for pluggable data format (sandbox) | good first issue · documentation · enhancement | 2 Sep 2026 (2 Sep 2026) | S | docs build, sandbox architecture, zero-comment entry |

### 3. Debezium — `debezium/debezium` · ★13,447 · Apache-2.0 (issues in [`debezium/dbz`](https://github.com/debezium/dbz))
**What:** change-data-capture platform: Kafka Connect connectors for PostgreSQL, MySQL, Oracle, MongoDB, etc., plus Debezium Server. CDC → events is exactly the plumbing behind CQRS read models and transactional outbox.
**Why Avanish:** Oracle SQL/MySQL/PL-SQL + Kafka + event-driven/CQRS interest; bank data pipelines are a natural long-term home. Connector contributions are self-contained (one module + one database).
**Health:** last commit 22 Dec 2026; **v3.8.0.Final (17 Dec 2026)**; 13.4k★. **Tracker moved to `debezium/dbz`** (`debezium/debezium` GFI = 0); **31 open `good first issue`** there. **Every one of the 10 most recently updated was assigned when checked** → healthy but competitive; watch the feed for fresh/unassigned ones.
**Onboarding:** [`CONTRIBUTING.md`](https://github.com/debezium/debezium/blob/main/CONTRIBUTING.md): JDK 21+, Docker, Maven wrapper (`./mvnw`), **DCO enforced** (`git commit -s`), issue in `debezium/dbz` first, then PR. CI runs DB containers.
**Risks:** top GFIs assigned (don't duplicate); long Maven/DB-container builds; Jira-migrated history (DBZ-xxxx) is noisy; connectors need domain reading. Was not a "grab any issue today" repo at check time.
**Best first:** comment on #3047/#2383 if they free up, or take a docs/examples item; alternatively start by reviewing an open connector PR to learn the module.

| Issue — all **OPEN** (assignee shown) | Label(s) | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#1810](https://github.com/debezium/dbz/issues/1810) Implement automated testing framework for `debezium-examples` — *KMohnishM* | good first issue · component/examples · type/task | 20 Dec 2026 (13 Apr 2026) | L | CI/test harness design, examples infra |
| [#3047](https://github.com/debezium/dbz/issues/3047) Add config option for `rewriteBatchedStatements=true` (JDBC) — *rk3rn3r* | good first issue · component/jdbc-connector · type/enhancement | 16 Dec 2026 (9 Nov 2026) | S–M | JDBC connector config, MySQL driver tuning |
| [#2383](https://github.com/debezium/dbz/issues/2383) Add links to our examples into the documentation — *Anuj-Kundar* | good first issue · component/documentation · type/task | 28 Nov 2026 (7 Aug 2026) | S | docs structure, examples catalogue |
| [#970](https://github.com/debezium/dbz/issues/970) More logging when skipping events [DBZ-7719] — *Sa-sketch-max* | good first issue · component/postgresql-connector · type/enhancement · migrated-from-jira | 1 Dec 2026 (11 Dec 2025) | S–M | PostgreSQL WAL decoding, event filtering, logging |

### 4. Keycloak — `keycloak/keycloak` · ★38,532 · Apache-2.0
**What:** enterprise identity & access management — SSO, OIDC/SAML, LDAP federation, admin console, fine-grained authz. Built on Quarkus.
**Why Avanish:** identity is core banking security; enterprise Java (Quarkus) + REST/admin UI; a recognisable name on a CV for a bank developer. `good first issue` items are genuinely scoped (UI, locale, NPE).
**Health:** last commit 22 Dec 2026; 26.8.4 (21 Dec 2026); 38.5k★. **6 open GFI, 3 unassigned** (#9769, #33018, #32640 are assigned). Also `help wanted`.
**Onboarding:** [`CONTRIBUTING.md`](https://github.com/keycloak/keycloak/blob/main/CONTRIBUTING.md): Maven wrapper, `docs/building.md`, **sign-off required (`--signoff`)**, Spotless (`./mvnw -Pspotless spotless:apply`), team ownership labels (`team/core-*`) guide the reviewer.
**Risks:** very large multi-module codebase; low-priority issues can sit for months; some GFIs have long threads (31 comments on #36116) — confirm scope first; integration tests are heavy.
**Best first:** #34763 (small admin-UI wording/enhancement) or #41640 (NPE after migration) if he wants a debugging challenge.

| Issue — all **OPEN**, **unassigned** | Label(s) | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#36116](https://github.com/keycloak/keycloak/issues/36116) `kc_locale` parameter not working as expected in Keycloak 25 (keycloak.v3 account theme) | good first issue · help wanted · area/account/ui · priority/low | 24 Sep 2026 (23 Dec 2024) | M | account UI theming, locale resolution, i18n |
| [#41640](https://github.com/keycloak/keycloak/issues/41640) NullPointerException after 26.3.2 migration | good first issue · kind/bug · area/core · priority/low | 8 Sep 2026 (4 Aug 2025) | M | core IAM, upgrade/migration paths, debugging |
| [#34763](https://github.com/keycloak/keycloak/issues/34763) In User Profile attribute config, Multivalued toggle is confusing | good first issue · kind/enhancement · area/admin/ui | 23 Jul 2026 (7 Nov 2024) | S | admin console UI, user-profile config |
| *assigned watch-list:* [#33018](https://github.com/keycloak/keycloak/issues/33018) Align placeholder syntax in docs — *vil2be* | good first issue · help wanted · area/docs | 12 Feb 2026 (17 Sep 2024) | S | docs conventions |

### 5. Micrometer — `micrometer-metrics/micrometer` · ★4,917 · Apache-2.0
**What:** vendor-neutral JVM metrics facade (the `MeterRegistry` API) behind Spring Boot Actuator; ships Datadog, CloudWatch, Prometheus and other registries.
**Why Avanish:** his Datadog + AWS CloudWatch + Spring Boot monitoring experience maps 1:1 (CloudWatch/Datadog registry issues are open); small modules, pure Java, high existing skill transfer.
**Health:** last commit 21 Dec 2026; 1.18.1 (17 Dec 2026); 4.9k★. **26 open `help wanted`**, the 10 most recent all unassigned. No `good first issue` label — `help wanted` is the entry label.
**Onboarding:** [`CONTRIBUTING.md`](https://github.com/micrometer-metrics/micrometer/blob/main/CONTRIBUTING.md): **DCO sign-off**, JDK 11+ to build (targets Java 8), Gradle wrapper, spring-javaformat, `./gradlew check`; registry integration tests need Docker (`dockerTest`).
**Risks:** `help wanted` is broader than GFI; several issues are 2019–2020 and design-heavy (`waiting for feedback`, e.g. #1700) — comment and agree approach before coding; Datadog/CloudWatch integration tests need credentials/containers.
**Best first:** #6404 (small nullability cleanup) or #4982 (docs de-duplication); #1784 CloudWatch is the most "his AWS" issue.

| Issue — all **OPEN**, **unassigned** | Label(s) | Updated (created) | Effort | What you'd learn |
|---|---|---|---|---|
| [#6404](https://github.com/micrometer-metrics/micrometer/issues/6404) Remove `@NullUnmarked` workaround for NullAway bug on generic types | help wanted · type: task · polish · nullability | 15 Dec 2026 (14 Jun 2025) | S | static analysis (NullAway), generics, build |
| [#4982](https://github.com/micrometer-metrics/micrometer/issues/4982) Remove duplicated Spring Boot configuration properties documentation | help wanted · documentation | 15 Dec 2026 (22 Apr 2024) | S | Spring Boot config metadata, docs build |
| [#1784](https://github.com/micrometer-metrics/micrometer/issues/1784) CloudWatch should publish `StatisticSet` when aggregations are done client-side | enhancement · help wanted · registry: cloudwatch | 22 Dec 2026 (10 Jan 2020) | M | CloudWatch metrics model, AWS SDK, registry internals |
| [#3911](https://github.com/micrometer-metrics/micrometer/issues/3911) Datadog Direct-to-Datadog API approach | enhancement · help wanted · registry: datadog | 8 Dec 2026 (15 Jun 2023) | M | Datadog ingest API, registry design, batching |

---

## Next 14 assessed — Tier B / C one-liners (why not in Top 5)

- **Apache Fineract (B+, strategic):** best mission fit — core banking, Java 25, Spring Boot, MySQL/Postgres, Gradle, 1.16.1 (29 Oct 2026), very active. Why not A: **all work is tracked in Apache Jira** (`repo:apache/fineract is:issue is:open` → 0); Jira login "can take a day or two" (CONTRIBUTING); PR title must carry a `FINERACT-xxxx:` id; Java 25 + Postgres Docker stack; very large domain-heavy codebase. Action: create Jira login now, watch [Jira FINERACT dashboard](https://issues.apache.org/jira/secure/Dashboard.jspa?selectPageId=12335824), then a docs/test/Jira-ticket PR.
- **Checkstyle (B):** already forked → lowest-friction first merge; 1 open GFI [#21417](https://github.com/checkstyle/checkstyle/issues/21417) ("Replace multi-line string concatenations with text blocks", updated 22 Dec 2026, created 31 Aug 2026, **unassigned**, labels `approved`, `miscellaneous`, `good first issue`, 92 comments); rare ladder labels `good second/third/fourth/fifth issue`. Low mission fit, but a good warm-up PR and `approved` means it is ready to implement.
- **Spring Modulith (B):** closest to his CQRS/events goal (event externalization, module boundaries) and Spring-native; but small backlog — 1 open `meta: contributions welcome` [#1048](https://github.com/spring-projects/spring-modulith/issues/1048) (Maven-site docs integration, updated 26 Oct 2026, unassigned, S) and 0 `meta: first timers only`; activity gap (last commit 27 Nov 2026).
- **Spring Boot (B):** he knows it cold, DCO is simple, but **0 open** issues carry either `status: first-timers-only` or `status: ideal-for-contribution` (both searches → total 0). Track its release notes for regressions or help on the issue tracker only after triage; not a starter-issue target today.
- **Spring Framework (B–):** `status: ideal-for-contribution` label exists; live count not checked (budget). Massive codebase; would be a long-arc goal after a Spring-adjacent PR.
- **OpenRewrite (B–):** recipe + test contributions are nice first PRs, but 0 open `good first issue` right now; very active (8.140.0 on 22 Dec 2026). Watch the label.
- **Axon Framework (B–):** pure CQRS/event-sourcing marker; **all issue search queries returned HTTP 422** (likely GitHub Issues disabled / tracker moved — unverified). Still actively released (v5.4.3, 8 Dec 2026) and requires a **CLA** via cla-assistant (verified in CONTRIBUTING) → extra friction.
- **Apache ShardingSphere (B–):** strong DB/SQL-optimizer fit (his Oracle/MySQL depth); labels `good first issue` / `good amateur issue` / `good pro issue` exist but **0 open** GFI; release 5.5.3 is Feb 2026 while commits continue → slower release cadence.
- **Quarkus (B–):** `good first issue` and `help wanted` labels exist, DCO verified; live count not checked. Big surface (Java 21+, Maven/Gradle); Keycloak is built on it — consider after Keycloak.
- **Liquibase (B–):** 2 open GFI: [#3876](https://github.com/liquibase/liquibase/issues/3876) (Oracle index case, unassigned, updated 5 Jun 2026) and #3334 (assigned); only 1 usable. Also `newContributors` label; licence not parsed (verify).
- **DBeaver (B–):** huge and popular (52.8k★, daily activity); 2 open GFI but **both assigned** and tagged `external`; Java SWT desktop code is a niche skill.
- **Flyway (B–):** 4 open `s: pull request welcome` issues are all stale (2019–2021; latest update 23 Oct 2025), e.g. R2DBC support #2502; no GFI label. Watch, don't start.
- **MOSIP (B–):** public-sector digital identity (MPL-2.0, Java, active — id-authentication & commons pushed 17–21 Dec 2026, 81/67 open issues). Issues/labels **not checked** (budget). `mosip/mosip-platform` does not exist (404) — it's a multi-repo org. Mission fit is high; revisit after Keycloak.
- **Mojaloop (C):** most contribution-friendly repo is `mojaloop/central-ledger` (Node.js — not JVM), 61★, pushed 22 Dec 2026, v21.0.7, labels `good first issue` + `help wanted` exist (live count not checked); `mojaloop/project` has 751 open non-code issues. Wrong stack for this slice; overlap: payments domain.
- **Mifos / openMF (C):** `openMF/mifosx` and `openMF/Deprecated-mifosx` are dead (last commit 4 Feb 2019); the backend was donated to Fineract. Active surfaces: `openMF/web-app` (Angular/TS, 411★, pushed 22 Dec 2026, 63 open issues — not checked) and Java `openMF/mifos-reporting-plugin` (38★, pushed 22 Dec 2026, 5 open). Start with Fineract instead.
- **Apache Camel (C):** 54 labels checked, **no starter labels**; integration/EIP is relevant but entry is via components + its own docs.
- **Apache Kafka (C):** huge/central, but only label `small`, no starter label; Apache Jira-driven workflow (unverified in-session) → high entry cost.
- **Apache SkyWalking (C):** `good first issue` label exists but **0 open**; observability relevant, so Micrometer is the better observability entry.
- **Apache Calcite (C):** `help wanted` exists but **0 open**; SQL parser/optimizer aligns with his Oracle/PL-SQL depth but the repo is in maintenance cadence (1.42.0, 31 May 2026).

---

## Best first PR for Avanish

**Pick: Testcontainers Java [#8797](https://github.com/testcontainers/testcontainers-java/issues/8797) — "Add `getR2dbcUrl` helper method to `JdbcDatabaseContainer`" (S–M, unassigned, open, updated 23 Sep 2026).**
- **Why:** pure Java API addition + unit tests on a class he effectively already uses from Spring Boot/JDBC; no domain ramp-up; the repo is MIT/active and the maintainers label this `good first issue` + `type/enhancement`; success is visible and reusable, and the follow-up (#1537 Hikari properties) keeps him in the same module.
- **Before coding:** read the 15-comment thread (scope may be refined), comment to claim; run `./gradlew spotlessApply` and `./gradlew check`; if maintainers say it is parked, pivot to #1537.
- **Warm-up (same week):** Checkstyle [#21417](https://github.com/checkstyle/checkstyle/issues/21417) — already forked, `approved` + `good first issue`, unassigned, updated today (92 comments → read the thread, the maintainers are iterating on it).
- **Second PR:** OpenSearch [#22918](https://github.com/opensearch-project/OpenSearch/issues/22918) (docs, S, unassigned) or Keycloak [#34763](https://github.com/keycloak/keycloak/issues/34763) (S, unassigned) to broaden beyond one repo.

**4-week ramp (≈4–6 h/week):** Wk 1 — read Testcontainers contributing docs, build once, comment/claim #8797 and open PR; Wk 2 — finish review cycles + Checkstyle #21417; Wk 3 — OpenSearch #23819 or Keycloak #34763; Wk 4 — Micrometer #6404/#1784 (Datadog/CloudWatch relevance) and watch the `debezium/dbz` GFI feed while creating a Fineract Jira login.

## Risks & things to double-check before acting

- **Counts drift daily.** All live-issue rows are point-in-time (22 Dec 2026); re-check the issue is open/unassigned before commenting.
- **Budget-limited coverage.** Live issue counts were checked for: Fineract, Spring Boot, Spring Modulith, Testcontainers, Checkstyle, OpenRewrite, Debezium (`debezium` + `dbz`), OpenSearch, Keycloak, SkyWalking, ShardingSphere, Liquibase, DBeaver, Micrometer, Calcite, Flyway, Axon (422). **Not checked live:** Spring Framework, Quarkus, Camel, Kafka, MOSIP, Mojaloop, Mifos, and the 3 org-discovery searches only gave repo metadata.
- **Fineract's zero GitHub issues is real, not a typo:** both `label:"help wanted"` and plain `is:issue is:open` returned 0; CONTRIBUTING points to Apache Jira. Any Fineract plan must start with Jira access; its `help wanted` label is effectively unused on GitHub.
- **Axon 422:** issue tracker appears moved/disabled; its "Ideal for Contribution" label exists but no live issue could be verified — treat as unverified.
- **Old starter issues are not always easy.** Many GFIs were opened 2018–2024 and have long comment threads; labels like `resolution/acknowledged`, `waiting for feedback`, `somedaymaybe` signal "discussed, not necessarily ready". Read before investing.
- **CLA/DCO:** DCO sign-off required for OpenSearch, Keycloak, Debezium, Micrometer, Spring Boot, Spring Modulith, Quarkus (verified in CONTRIBUTING); Axon uses CLA (cla-assistant); Testcontainers/Checkstyle — no CLA statement seen (unverified); Fineract is ASF (ICLA for non-trivial work — general ASF policy, not verified in-session). Use `git commit -s` from day one.
- **Licences not parsed:** Liquibase, Mojaloop (GitHub shows NOASSERTION), Checkstyle (website states Apache-2.0 but not parsed from repo page) — confirm LICENSE before reuse.
- **"Updated" ≠ "created":** many good-first issues are years old; prefer newly created ones (#23819, #23777, #3047) when you want a clean scope, or long-running well-specified ones (#1537, #8797).
- **Review cadence:** OpenSearch/Keycloak/Fineract can take weeks per review; Testcontainers/Checkstyle/Micrometer are the quickest feedback loops.

## Sources (fetched 22 Dec 2026)

**Repo health (repo page + `commits.atom` + `releases.atom`):** `github.com/{apache/fineract, openMF/web-app, mojaloop/central-ledger, spring-projects/spring-boot, spring-projects/spring-modulith, spring-projects/spring-framework, testcontainers/testcontainers-java, keycloak/keycloak, openrewrite/rewrite, AxonFramework/AxonFramework, apache/shardingsphere, apache/camel, checkstyle/checkstyle, quarkusio/quarkus, debezium/debezium, flyway/flyway, liquibase/liquibase, apache/calcite, apache/kafka, opensearch-project/OpenSearch, apache/skywalking, micrometer-metrics/micrometer, dbeaver/dbeaver}`; org discovery `GET /search/repositories?q=org:{mosip,openMF,mojaloop}&sort=stars`.

**Labels checked** (all pages via `/labels`): e.g. [fineract](https://github.com/apache/fineract/labels), [spring-boot](https://github.com/spring-projects/spring-boot/labels), [spring-modulith](https://github.com/spring-projects/spring-modulith/labels), [testcontainers-java](https://github.com/testcontainers/testcontainers-java/labels), [checkstyle](https://github.com/checkstyle/checkstyle/labels), [openrewrite](https://github.com/openrewrite/rewrite/labels), [debezium](https://github.com/debezium/debezium/labels), [dbz](https://github.com/debezium/dbz/labels), [keycloak](https://github.com/keycloak/keycloak/labels), [OpenSearch](https://github.com/opensearch-project/OpenSearch/labels), [shardingsphere](https://github.com/apache/shardingsphere/labels), [liquibase](https://github.com/liquibase/liquibase/labels), [dbeaver](https://github.com/dbeaver/dbeaver/labels), [micrometer](https://github.com/micrometer-metrics/micrometer/labels), [calcite](https://github.com/apache/calcite/labels), [flyway](https://github.com/flyway/flyway/labels), [camel](https://github.com/apache/camel/labels), [kafka](https://github.com/apache/kafka/labels), [skywalking](https://github.com/apache/skywalking/labels), [quarkus](https://github.com/quarkusio/quarkus/labels), [Axon](https://github.com/AxonFramework/AxonFramework/labels), [mojaloop central-ledger](https://github.com/mojaloop/central-ledger/labels).

**Issue-search queries (REST `/search/issues`, `is:issue is:open`, 22 Dec 2026):** Fineract `help wanted` → 0; Fineract all → 0; Spring Boot `status: first-timers-only` → 0, `status: ideal-for-contribution` → 0; Spring Modulith `meta: first timers only` → 0, `meta: contributions welcome` → 1; Testcontainers `good first issue` → 7; Checkstyle `good first issue` → 1; OpenRewrite `good first issue` → 0; Debezium `good first issue` → 0, **dbz** `good first issue` → 31; OpenSearch `good first issue` → 69; Keycloak `good first issue` → 6; SkyWalking `good first issue` → 0; ShardingSphere `good first issue` → 0; Liquibase `good first issue` → 2; DBeaver `good first issue` → 2; Micrometer `help wanted` → 26; Calcite `help wanted` → 0; Flyway `s: pull request welcome` → 4; Axon `Ideal for Contribution` → HTTP 422.

**CONTRIBUTING / onboarding docs (raw):** [Fineract](https://github.com/apache/fineract/blob/develop/CONTRIBUTING.md) · [Testcontainers](https://github.com/testcontainers/testcontainers-java/blob/main/docs/contributing.md) · [OpenSearch](https://github.com/opensearch-project/OpenSearch/blob/main/CONTRIBUTING.md) · [Keycloak](https://github.com/keycloak/keycloak/blob/main/CONTRIBUTING.md) · [Debezium](https://github.com/debezium/debezium/blob/main/CONTRIBUTING.md) · [Micrometer](https://github.com/micrometer-metrics/micrometer/blob/main/CONTRIBUTING.md) · [Spring Boot](https://github.com/spring-projects/spring-boot/blob/main/CONTRIBUTING.adoc) · [Spring Modulith](https://github.com/spring-projects/spring-modulith/blob/main/CONTRIBUTING.adoc) · [Quarkus](https://github.com/quarkusio/quarkus/blob/main/CONTRIBUTING.md) · [Axon](https://github.com/AxonFramework/AxonFramework/blob/main/CONTRIBUTING.md) · [ShardingSphere](https://github.com/apache/shardingsphere/blob/master/CONTRIBUTING.md) · [Camel](https://github.com/apache/camel/blob/main/CONTRIBUTING.md).

**Issue URLs:** every issue linked in the Top-5 tables and B/C section was returned by the search above as **open**; the assignee column for Debezium reflects the API's `assignees` field at check time. The exact rendered issue pages were not opened individually (API budget); re-verify one click before starting.
