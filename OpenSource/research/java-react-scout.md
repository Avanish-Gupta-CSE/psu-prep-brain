# Java backend + React — fresh-issue scout (25 Dec 2026)

**Verified:** 25 Dec 2026, 20:40–21:45 IST (15:10–15:45 UTC) · **Scout:** scout-java-react · **Task:** task-7
**Scope:** NEW repos only (ClickStack excluded) where the **backend is Java / Spring / J2EE** and the **UI is React, TS or server-rendered HTML**. Profile used: Avanish — Java, Spring Boot, JSP/J2EE, Oracle/MySQL/PL-SQL, React/TS, Docker.
**Snapshot:** every "free" claim is a 25 Dec 2026 snapshot. Fresh GitHub issues in these repos attract PRs within hours–days (we saw 10+ examples below); re-run the check before commenting.

---

## Verdict first

| # | Project | Take this (genuinely free, 25 Dec 2026) | Created | Effort | Why it wins |
|---|---|---|---|---|---|
| **1** | **[OpenMetadata](https://github.com/open-metadata/OpenMetadata)** | **[#41687](https://github.com/open-metadata/OpenMetadata/issues/41687)** — DQ-test Dimension not shown on Edit after save · backup **[#41688](https://github.com/open-metadata/OpenMetadata/issues/41688)** — Tier still listed under Classification after removal | 25 Dec 2026 | S–M | The cleanest Java-backend + React-UI product here: **Java 21 / Dropwizard 5 backend, React 18.2 + TS 5.9 UI** (Vite). Huge same-day bug flow, no CLA, issues are tracked on GitHub. #41687 is a pure React state bug. |
| **2** | **[Keycloak](https://github.com/keycloak/keycloak)** | **[#56557](https://github.com/keycloak/keycloak/issues/56557)** — log why the Admin REST API rejects a token missing `kc-admin-api` · **[#56572](https://github.com/keycloak/keycloak/issues/56572)** — SAML client PKCS12 export missing the private key | 23 / 24 Dec 2026 | S–M / M | **Java 21 (25 ok) Quarkus + React 19.3 admin console**; enterprise identity is banking-relevant. Both issues crisp, 0 comments, no PR. Gates: **DCO sign-off + AI-disclosure** (manageable). |
| **3** | **[DataHub](https://github.com/datahub-project/datahub)** | **[#22400](https://github.com/datahub-project/datahub/issues/22400)** — `ingestProposalBatch` 422 when an aspect and its dependency are in the same batch · **[#22176](https://github.com/datahub-project/datahub/issues/22176)** — OpenLineage: SQL in `transformOperation` duplicates lineage edges | 21 / 12 Dec 2026 | M / M–L | **JDK 25 Gradle + React 17/TS 6 (`datahub-web-react`)**; deep Java core (validators, Rest.li). Harder but real backend depth. No CLA/DCO found. |

### Exact claim-check lines (25 Dec 2026, ~15:40 UTC)

- **OpenMetadata #41687** — **OPEN, unassigned, 0 comments, no linked PR, no open PR mentions 41687, no claim comment** (all 160 open PRs + the 200 most recent merged PRs, 21–25 Dec, title+body grepped; issue timeline has no cross-referenced PR). Label `bug`. Author `burakdogangazi`, association NONE.
- **OpenMetadata #41688** — **OPEN, unassigned, 0 comments, no linked PR, no open PR mentions 41688, no claim comment.** Label `bug`.
- **OpenMetadata #41689** — **OPEN, unassigned, 0 comments, no linked PR, no open PR mentions 41689, no claim comment.** Label `bug`.
- **Keycloak #56572** — **OPEN, unassigned, 0 comments, no linked PR, no open PR mentions 56572, no claim comment** (all 765 open PRs + 200 merged, 3–23 Dec; timeline clean). Labels `area/saml`, `kind/bug`, `status/triage`, `team/core-protocols`.
- **Keycloak #56557** — **OPEN, unassigned, 0 comments, no linked PR, no open PR mentions 56557, no claim comment.** Labels `kind/enhancement`, `status/triage`.
- **Keycloak #56551** (third free) — **OPEN, unassigned, 0 comments, no linked PR, no open PR mentions 56551, no claim comment.** Labels `kind/bug`, `area/observability`, `status/triage`, `team/cloud-native`, `team/production-readiness`.
- **DataHub #22400** — **OPEN, unassigned, 1 comment (bot only: `github-actions` posts "Linear: CAT-4622"), no linked PR, no open PR mentions 22400, no claim comment** (all 984 open PRs + 200 merged, 8–24 Dec; timeline clean, cross-refs are to two closed issues only). No labels.
- **DataHub #22176** — **OPEN, unassigned, 1 comment (bot only: `github-actions` "Linear: ING-5053"), no linked PR, no open PR mentions 22176, no claim comment.** No labels.
- **DataHub #21622** — free by the same tests (1 bot comment) **but it is a "to decide" design issue**, not a ready fix → not recommended.

### ⚠️ Trap found: OpenMetadata #41691 is **by design** — do not take it
#41691 ("Enabling Mutually Exclusive on a Classification via Edit does not persist") is OPEN, unassigned, 0 comments and has no PR — it would have passed every check. But the repo has an **Accepted ADR**: [*"A classification's Mutually Exclusive setting is fixed at creation"* (11 Dec 2026)](https://github.com/open-metadata/OpenMetadata/blob/main/docs/decisions/2026-12-11-classification-mutual-exclusivity-is-set-at-creation.md). The server intentionally keeps the stored value; the UI intentionally disables the toggle on edit (`TagsForm.tsx`); guard tests exist (`ClassificationResourceIT.patchAndPut_keepMutuallyExclusiveAsCreated`). The same reporter filed #41687–#41691 in one hour on 25 Dec; one of the four is already contradicted by an ADR. **Read the ADRs before coding any OpenMetadata issue.**

---

## Method — what "free" meant this time (stricter than before)

1. `gh search issues --repo R --state open --created >=2026-11-20`, kept only unassigned issues (labels shown).
2. `gh issue view N --json state,assignees,labels,createdAt,comments,closedByPullRequestsReferences,projectItems` → read **every** comment; searched the body for "I'd like to work on this"/"assign me"/"claim"; checked `closedByPullRequestsReferences` (empty for all finalists).
3. **Bulk PR grep**: `gh pr list --state open --limit 1000 --json number,title,body` and the 200 most recent merged PRs for each repo; regex the bare issue number through **title + body**. Counts on 25 Dec: OpenMetadata **160 open**, Keycloak **765 open**, DataHub **984 open**, Druid **117 open**, Pinot **413 open** (the Pinot grep fetched the newest 300 only — caveat below). (This is the check that catches "covered by a PR that never got linked".)
4. **Timeline API** `repos/R/issues/N/timeline` → no `cross-referenced` PR, no `connected`, no `assigned` events for the finalists (also catches mentions in PR comments).
5. **Stack from real files**: `pom.xml` / `build.gradle` for Java, the UI `package.json` for React/TS. Activity from `gh api repos/R` + `releases/latest` + last commit.
6. **Gates** read from each repo's `CONTRIBUTING.md` (CLA/DCO, AI policy, issue rules). No cloning, no comments, no claims, no pushes.
7. Caveats: merged-PR coverage is the last 200 only; GitHub search index lag not relied on (core API reads); an author can still self-claim silently later. A bot comment (github-actions Linear link) is **not** a human claim.

---

## Scorecard — 14 assessed

| Project | Java version / stack | UI | Gates (from repo docs, 25 Dec 2026) | Activity (25 Dec 2026) | Free issue? | Verdict |
|---|---|---|---|---|---|---|
| **[OpenMetadata](https://github.com/open-metadata/OpenMetadata)** | **Java 21** (maven-compiler source/target 21), Maven, **Dropwizard 5.0.2** | **React ^18.2.0**, TS 5.9.3, Vite ^8.4.4 (`openmetadata-ui/.../ui/package.json`) | **No CLA/DCO found** in CONTRIBUTING. PR must link an issue (`Fixes #NNNN` title/body); issue must sit in the **"Shipping"** project with Status/Source/Priority/Domain/Release set (ours are not — maintainers set it); first-PR CI needs "Approve and run"; AI review bots; 1 change per PR | 16,179★ · Apache-2.0 · commit 25 Dec · release **2.1.2** (16 Dec) | **3 free** (#41687, #41688, #41689); #41691 invalid (ADR) | **TOP 1** |
| **[Keycloak](https://github.com/keycloak/keycloak)** | **Java 21 min** (`java.server.minimum.version`; docs: JDK 21 or 25), Maven wrapper, Quarkus | **React ^19.3.1** admin console (`js/apps/admin-ui`), TS ^5.9.3, Vite ^7.3.5 | **DCO sign-off required** (`git commit --signoff`); **generative-AI policy**: allowed, must understand it & **disclose agent usage in the PR**; issue required for every PR; discussion first for larger changes; single squashed commit; **new contributors max 2 open PRs**; no CLA found | 38,741★ · Apache-2.0 · commit 23 Dec · release **26.8.4** (21 Dec) | **2 free** (#56557, #56572) + #56551 | **TOP 2** |
| **[DataHub](https://github.com/datahub-project/datahub)** | **JDK 25 default** (`build.gradle ext.jdkVersionDefault=25`; docs say Java 25), Gradle, Docker, Node 22 | **React ^17.0.0**, TS ^6.0.3, Vite ^6 (`datahub-web-react/package.json`) | **No CLA/DCO found** in `docs/CONTRIBUTING.md`; PR title format; **feature requests go to feature-requests.datahubproject.io** (not GitHub); repo carries `AGENTS.md`/`CLAUDE.md` agent guides | 13,151★ · Apache-2.0 · commit 24 Dec · release **v1.10.0** (11 Dec) | **2 free** (#22400, #22176); #21622 = design question | **TOP 3** |
| [Apache Druid](https://github.com/apache/druid) | Java 25, Maven | React ^19.3.0 web-console | Apache project (ICLA expected; not read) | 14,108★ · pushed 25 Dec · druid-39.0.0 (2 Dec) | **No usable one.** Every fresh bug I checked already has a PR (#21045→#21047, #21290→#21291, #21286→#21287, #21284→#21285, #21257→#21258, #21249→#21256, #21238→#21259, #21175→#21176, #21302→#21303). Leftovers: #21317 flaky test, #21182 proposal, #20999 API cleanup, #20963 JDK CVE bump | **WATCH** |
| [Apache Pinot](https://github.com/apache/pinot) | Java 25, Maven | React 16.14 `pinot-controller-ui` (TS 5.7.3, Vite 8) | Apache (not read) | 6,189★ · pushed 25 Dec · release-1.6.1 (11 Dec) | **No.** #20679→#20680, #20634→#20635, #20611→#20612, #20589→#20591, #20576→#20579, #20413→#20414, #20412→#20471, #20342→#20343. Only #20547 had no PR (3 comments, unread); 413 open PRs = high duplicate risk | **WATCH** |
| [Jmix](https://github.com/jmix-framework/jmix) | Java + Vaadin Flow UI (server-rendered HTML, **not React**) | Flow UI | README: **"This repository does not accept pull requests"** (mirror of the team's private repo; only `jmix-translations` takes PRs) | Active; 12+ fresh `size: S` issues (e.g. #6119, #6115, #6112, #6099) all look free | Free on paper, **no PR lane** | **REJECT** |
| [Camunda 8](https://github.com/camunda/camunda) | Java (Zeebe etc.) + React web apps | React | Not read | Fresh flow dominated by internal `kind/task` and agent-workflow tickets ("[aw] mutation-testing-pr-review timed out", Optimize "serve…" tasks) | **No clean starter verified** | **WATCH** |
| [JHipster generator](https://github.com/jhipster/generator-jhipster) | **TypeScript/Yeoman** — it *generates* Java+React apps; the repo itself is not Java | n/a | Not read | Fresh unassigned: #36801 JDL entity silently ignored (6 Dec, c=1), #36520 (c=5) | Not claim-checked | **REJECT (wrong codebase)** |
| [OpenMRS](https://github.com/openmrs) | Java (openmrs-core) + React O3 microfrontends (separate repos) | React (O3) | Jira/Talk for much of the backend | **0** issues created 20 Nov–25 Dec in `openmrs-core` and `openmrs-esm-core`; org-wide fresh ones are docs + Angular `openmrs-ngx-formentry` | None | **WATCH** |
| [DHIS2](https://github.com/dhis2/dhis2-core) | Java + React app | React | Work is tracked in Jira | **0** fresh issues in `dhis2-core` in the window | None | **WATCH** |
| [Hilla](https://github.com/vaadin/hilla) | Java + React/TS (Vaadin's React lane) | React | Not read | **0** fresh issues in the window | None | **WATCH** |
| [PrimeReact](https://github.com/primereact/primereact) / PrimeFaces | — / JSF components (server-side Java UI) | React component lib / JSF | n/a | n/a | n/a | **REJECT — no Java backend repo** |
| [OpenSearch](https://github.com/opensearch-project/OpenSearch) + [Dashboards](https://github.com/opensearch-project/OpenSearch-Dashboards) | Java engine; Dashboards is TS/React **in a separate repo** | React 18 | DCO (per earlier scout) | Per the 25 Dec observability scout: no free starter, GFIs claimed | None | **WATCH** |
| Spring Modulith / Boot | Java/Spring | none | — | Lead's known case: #1048 is covered by open PR #1641 | None verified | **REJECT now** |

---

## 1. OpenMetadata — best stack match, freshest bugs

**Repo:** [open-metadata/OpenMetadata](https://github.com/open-metadata/OpenMetadata) · Apache-2.0 · 16.2k★ · last commit 25 Dec 2026 · release 2.1.2 (16 Dec)
**Stack evidence:** [pom.xml](https://github.com/open-metadata/OpenMetadata/blob/main/pom.xml) → maven-compiler source/target `21`, `dropwizard.version` 5.0.2 · [UI package.json](https://github.com/open-metadata/OpenMetadata/blob/main/openmetadata-ui/src/main/resources/ui/package.json) → `react ^18.2.0`, `typescript 5.9.3`, `vite ^8.4.4`, scripts `start` (Vite dev), `test` (node --test + Jest), `playwright:run`.
**Why it fits:** Java (Dropwizard) REST/metadata backend + a big React/TS admin UI — data catalog / data quality / lineage is close to the data-platform work Avanish knows; the repo ships multiple small bugs a day and tracks them on GitHub.

### Free issues (25 Dec 2026)

| Issue | Created | Labels | Claim check | Effort | What you'd do |
|---|---|---|---|---|---|
| **[#41687 — Updated Data Quality Test Dimension is not reflected on the Edit screen](https://github.com/open-metadata/OpenMetadata/issues/41687)** | 25 Dec, 12:05 UTC | `bug` | OPEN · unassigned · 0 comments · no linked PR · no PR mentions it ✅ | **S–M** | DQ test dimension saves and shows on the dimension cards, but reopening **Edit** shows the old value → stale form initial state / cached test-case object. React/TS state bug. |
| **[#41688 — Database remains listed under Classification Tier assets after Tier tag is removed](https://github.com/open-metadata/OpenMetadata/issues/41688)** | 25 Dec, 12:08 UTC | `bug` | OPEN · unassigned · 0 comments · no linked PR · no PR mentions it ✅ | **S–M** | Database page resets to "Add Tier" but Classification → Tier asset list still shows it. Could be tag-usage/search-index propagation (backend) or a stale UI query — investigate then fix whichever; broader blast radius. |
| [#41689 — "+" buttons for Synonyms, Related Terms, References missing on first entry for Data Steward](https://github.com/open-metadata/OpenMetadata/issues/41689) | 25 Dec, 12:09 UTC | `bug` | OPEN · unassigned · 0 comments · no linked PR · no PR mentions it ✅ | S–M | **Free, but holds a caveat**: the reporter's custom role/policy may simply not grant the edit permission → could be expected behaviour. Ask before investing. |
| ~~[#41691 — "Mutually Exclusive" via Edit does not persist](https://github.com/open-metadata/OpenMetadata/issues/41691)~~ | 25 Dec | `bug` | Passes the mechanical checks — **but by design** | — | **REJECT**: [ADR 2026-12-11](https://github.com/open-metadata/OpenMetadata/blob/main/docs/decisions/2026-12-11-classification-mutual-exclusivity-is-set-at-creation.md); `TagsForm.tsx` disables the toggle; guard test exists. |

**Code pointers (from code search, 25 Dec):**
- #41687 → UI files: `openmetadata-ui/src/main/resources/ui/src/components/Database/Profiler/DataQualityTab/` (`DataQualityTab.test.tsx`), `components/DataQuality/AddDataQualityTest/components/transformTestCaseFormData.ts`, `pages/…`; grep `dataQualityDimension`. Hypothesis: the Edit modal initialises from a previously fetched/cached `testCase` object (or doesn't refetch after PATCH). Test can be Jest with mocked test-case data.
- #41688 → grep `tagUsage` / `mutuallyExclusive` / `TagsPage` (`TagsForm.tsx`, `tagFormFields.tsx`); determine whether the asset list comes from the search index (eventual) or the entity store. If index-only, the fix may be invalidation on tag removal.
- #41691 (don't) → server `ClassificationRepository.ClassificationUpdater.entitySpecificUpdate` keeps `mutuallyExclusive`; the ADR spells out why.

**Setup/test hints:** Java 21 + Maven for the backend, the OM docs "Build Code and Run Tests" page (linked from CONTRIBUTING; the raw path 404s on main) for the full Docker Compose stack (MySQL/Elasticsearch) — a UI bug needs a running OM 2.1.2 instance with an admin login (the reporter used 2.1.2). UI: `cd openmetadata-ui/src/main/resources/ui && yarn && yarn start`; tests `yarn test` (Jest component tests are the realistic target for #41687), E2E `yarn playwright:run`. UI changes should include evidence (CONTRIBUTING asks for a screen recording for UI features; for a bug, before/after shots + Jest test).
**Risks:**
- **Untriaged**: filed by a non-member today, label only `bug`, **not in the Shipping project**, no maintainer reply. Ask in the issue for triage + Shipping project fields before writing code; the PR metadata check likely fails until the issue is in the project (maintainers can set the fields).
- Reporter's batch has one already disproved by an ADR (#41691) → confirm #41687/#41688 reproduce and are not by design (grep `docs/decisions/`).
- Full-stack repro is heavy (Docker, admin + non-admin users, DQ test data). #41688 may be index-latency rather than a bug.
- Fresh OM UI bugs often get an agent/community PR within hours–days (we saw ~15 PRs opened the same week for sibling issues). Comment early, one issue only.
- Gate is process-heavy: `Fixes NNNN: …` title, linked issue, AI review bots, CI needs first-PR approval.

---

## 2. Keycloak — cleanest process, banking-relevant

**Repo:** [keycloak/keycloak](https://github.com/keycloak/keycloak) · Apache-2.0 · 38.7k★ · last commit 23 Dec 2026 · release 26.8.4 (21 Dec)
**Stack evidence:** [pom.xml](https://github.com/keycloak/keycloak/blob/main/pom.xml) → `java.server.minimum.version` 21 (docs/building.md: JDK 21 or 25); Quarkus. [js/apps/admin-ui/package.json](https://github.com/keycloak/keycloak/blob/main/js/apps/admin-ui/package.json) → `react ^19.3.1`, `vite ^7.3.5`; [js/package.json](https://github.com/keycloak/keycloak/blob/main/js/package.json) → TS ^5.9.3.
**Why it fits:** IAM/SSO for banks — real Java enterprise code; the Admin Console is React. **Note:** every fresh *React* issue I saw got a PR within a day (#56566→#56567, #56554→#56555, #56527→#56561, #56535→#56549), so the free ones are backend.

### Free issues (25 Dec 2026)

| Issue | Created | Labels | Claim check | Effort | What you'd do |
|---|---|---|---|---|---|
| **[#56557 — Improve diagnostics when the Admin REST API rejects a token missing the required audience or kc-admin-api scope](https://github.com/keycloak/keycloak/issues/56557)** | 23 Dec, 21:25 UTC | `kind/enhancement`, `status/triage` | OPEN · unassigned · 0 comments · no linked PR · no PR mentions it ✅ | **S–M** | Add **one WARN per rejected request** naming the client, the realm and the `kc-admin-api` scope, under a **dedicated log category** that can be silenced (like `full-scope-allowed`). Goals/non-goals are spelled out in the issue: don't change the 401, the audience check, its default or check order. Trace the two debug lines quoted (`Expected audience not available in the token`, `Token is missing the required admin API scope`). |
| **[#56572 — Keycloak 26.8.x – SAML client PKCS12 export missing private key](https://github.com/keycloak/keycloak/issues/56572)** | 24 Dec, 13:16 UTC | `area/saml`, `kind/bug`, `status/triage`, `team/core-protocols` | OPEN · unassigned · 0 comments · no linked PR · no PR mentions it ✅ | **M** | Regression 26.7.4 → 26.8.2/26.8.4: Clients → Keys → Export → PKCS12 downloads a store with the cert but **no private-key entry** (Windows reports wrong password; OpenSSL/ASN.1 errors). Find the export path, diff the 26.7→26.8 keystore code, add a round-trip test that loads the P12 with the given password and asserts a `PrivateKeyEntry`. |
| [#56551 — OpenTelemetry API usage warning when metrics are enabled, even with tracing disabled](https://github.com/keycloak/keycloak/issues/56551) | 23 Dec, 16:45 UTC | `kind/bug`, `area/observability`, `status/triage`, `team/cloud-native`, `team/production-readiness` | OPEN · unassigned · 0 comments · no linked PR · no PR mentions it ✅ | M | Third free option; more investigation-flavoured (find who calls the OTel API when tracing is off). |

**Setup/test hints:** JDK 21/25 + Git; use `./mvnw` (don't install Maven); `./mvnw clean install -DskipTests` or the module you touch; formatting `./mvnw -Pspotless spotless:check` / `spotless:apply`; tests per `docs/tests-development.md` (SAML/keystore tests usually in the `testsuite/integration-arquillian` base tests or `services` unit tests). Admin UI (if ever needed): pnpm in `js/` — not required for these two.
**Gates (verbatim facts from [CONTRIBUTING.md](https://github.com/keycloak/keycloak/blob/main/CONTRIBUTING.md)):**
- **DCO** — "sign-off all commits with the `--signoff` option".
- **Generative AI** is allowed, but you must understand the change, engage with review, be able to revise it yourself, **disclose agent usage in the PR description**, and keep licensing Apache-2.0. (So this project is usable with agent help — just disclose.)
- Every PR must have an associated GitHub issue; single squashed commit rebased on main; commit message links the issue; **new contributors may have at most 2 open PRs**; discussion first for larger changes.
- No CLA found; the DCO is the requirement.
**Risks:**
- Both carry `status/triage` — maintainers haven't accepted them yet. A short "happy to pick this up if the approach is right" comment is prudent (especially for the logging design).
- **#56557's author `Hakaou` is a contributor with 7 open PRs in flight**, several fixing adjacent token-validation/401 issues (#56513, #56514, #56555, #56507) — high chance they self-fix. Consider #56572 first (filed by a non-member, 0 comments, untouched) or ask on #56557.
- Big repo, long CI; the SAML keystore regression is crypto-adjacent (java.security, KeyStore/PKCS12, Windows import). Debugging needs care; the admin-UI React code is not touched by either fix.
- Review latency is real (the CONTRIBUTING says so).

---

## 3. DataHub — real Java core, harder ticket

**Repo:** [datahub-project/datahub](https://github.com/datahub-project/datahub) · Apache-2.0 · 13.2k★ · last commit 24 Dec 2026 · release v1.10.0 (11 Dec)
**Stack evidence:** [build.gradle](https://github.com/datahub-project/datahub/blob/master/build.gradle) → `ext.jdkVersionDefault = 25`, Gradle toolchain; [docs/developers.md](https://github.com/datahub-project/datahub/blob/master/docs/developers.md) → Java 25, Docker, Node 22, Docker ≥8GB for tests; [datahub-web-react/package.json](https://github.com/datahub-project/datahub/blob/master/datahub-web-react/package.json) → `react ^17.0.0`, `typescript ^6.0.3`, `vite ^6`.
**Why it fits:** the GMS/metadata service is Java (Rest.li + Spring-ish modules) and the UI is a genuinely large React app. Data lineage/quality is close to Avanish's data-platform background. But issues come with deep invariants.

### Free issues (25 Dec 2026)

| Issue | Created | Claim check | Effort | What you'd do |
|---|---|---|---|---|
| **[#22400 — ingestProposalBatch refused with 422 when a logicalParent or structured property assignment comes with its dependency in the same request](https://github.com/datahub-project/datahub/issues/22400)** | 21 Dec, 17:20 UTC | OPEN · unassigned · **1 comment = github-actions "Linear: CAT-4622" bot link only** · no linked PR · no PR mentions it ✅ | **M** | A batch carrying `schemaMetadata` + a column's `logicalParent`, or a `propertyDefinition` + its assignments, fails **the whole request** with 422. Cause is spelled out with line links: `LogicalParentFieldPathValidator` reads `schemaMetadata` only from the persisted retriever; `StructuredPropertiesValidator` does the same for `propertyDefinition`; `AspectPayloadValidator` only hands each validator the batch items it is registered for. **Two acceptable directions** (issue says "Either of"): let validators see the same-request dependency, or at least stop one bad proposal taking the batch down. The `datahub-rest` sink's default `ASYNC_BATCH` mode makes this hit real recipes. |
| **[#22176 — OpenLineage: move the job SQL out of the fine-grained lineage transformOperation](https://github.com/datahub-project/datahub/issues/22176)** | 12 Dec, 09:30 UTC | OPEN · unassigned · **1 comment = github-actions "Linear: ING-5053" bot link only** · no linked PR · no PR mentions it ✅ | **M–L** | SQL sits in `transformOperation`, which is part of the patch key → every SQL text change (even whitespace) adds duplicate column edges and stores SQL once per column pair. Proposal: keep `transformOperation` to tags (e.g. `DIRECT:IDENTITY`), record the SQL once (e.g. a Query entity referenced by the `query` field). **Needs a maintainer nod** — it changes keys again and needs a breaking-change entry like #19736. |
| ~~[#21622 — Authorize UPSERT on a schema field like PATCH](https://github.com/datahub-project/datahub/issues/21622)~~ | 25 Nov | Free (1 bot comment, no PR) but **filed by a COLLABORATOR as a "To decide:" question** | — | **REJECT as starter** — it asks maintainers to decide policy (update vs create, breaking-change list), not a ready code fix. |
| ~~[#22248 — removing Pinned Links leaves Core with no way to add home-page links](https://github.com/datahub-project/datahub/issues/22248)~~ | 15 Dec | Free, 1 bot comment | — | **REJECT** — product/Core gap; feature requests go to the feature-requests portal, not GitHub. |

**Code pointers (all from the issue itself):**
- #22400 → `metadata-io/src/main/java/com/linkedin/metadata/aspect/validation/LogicalParentFieldPathValidator.java`; `metadata-io/.../structuredproperties/validation/StructuredPropertiesValidator.java`; `entity-registry/.../aspect/plugins/validation/AspectPayloadValidator.java`; the 422 is raised in `metadata-service/restli-servlet-impl/.../entity/AspectResource.java`.
- #22176 → Java OpenLineage converter under `metadata-integration/java/`; grep `transformOperation`.

**Setup/test hints:** JDK 25, Docker (≥8GB), Node 22; docs `developers.md`; from-source run `./gradlew quickstartDebug`; module tests e.g. `./gradlew :metadata-io:test`. 984 open PRs → check for a new PR before every push.
**Gates:** `docs/CONTRIBUTING.md` → **no CLA/DCO found**; follow the PR title format; feature ideas → feature-requests.datahubproject.io; repo has `AGENTS.md` and `CLAUDE.md` (agent guidance, not a ban). PRs are labelled by paths.
**Risks:**
- #22400 is real but the fix likely needs a **maintainer decision** between the two options (batch-aware validators vs isolating a failing proposal) — comment first with the trade-off. Touching validators = entity write path semantics; tests could be heavy.
- #22176 is a **proposal** with a breaking-change migration — do not code it before a nod.
- Issues are auto-linked to internal Linear tickets (CAT-… / ING-…), so someone internally may be tracking them; that is not a GitHub claim but lowers the odds a maintainer waits for an external PR.
- `datahub-web-react` is on **React 17** (not a modern-React portfolio piece); the two free issues are backend anyway.

---

## Rejected / watch list (with the covering PRs)

**OpenMetadata (fresh list was 30+; only 3 free UI bugs)**
- #41691 — **by design** (ADR above). Reject.
- Already covered by an open PR: #41686→[#41692](https://github.com/open-metadata/OpenMetadata/pull/41692), #41684→#41685, #41682→#41683, #41668→#41669, #41662→#41674, #41658→#41659, #41655→#41657, #41651→#41652, #41570→#41572, #41544→#41545, #41548→#41550, #41547→#41549, #41506→#41596.
- Free but non-starters (from the same window): #41606/#41605 (pandas regex ReDoS), #41599 (BigQuery profiler), #41509 (DynamoDB scan), #41505 (schemaFilterPattern) — ingestion/Python, deep backend; #41686 block is Java but taken.

**Keycloak**
- Taken within a day: #56569→#56570, #56566→#56567, #56554→#56555, #56574→#56575, #56564→#55427, #56560→#56562, #56546→#56547, #56535→#56549, #56527→#56561, #56512→#56513, #56509→#56514, #56506→#56507, #56533→#56553.
- #56580 (Unify cache-key construction on StringSerialization) — free, 0 comments, but authored by a Keycloak maintainer (`sguilhen`) and a repo-wide refactor → not a first PR.
- #56523 (Cross-realm authorization resource deletion) — security weakness, `priority/important`, `severity/low`. Security-sensitive: don't grab; let the security team drive it.
- All the fresh **React Admin-UI** issues (#56566 validation errors, #56556 group members, #56544 org settings) were taken → hence backend picks.

**DataHub**
- Everything else in the fresh list already has a PR: #21843→#21960, #21842→#21871, #21805→#21806, #21807→#21838, #21620→#21687, #22291→#22292, #22311→#22312, #22378→#22381, #22261→#22262, #22181→#22184, #22087→#22130, #22026→#22027.
- #21622 — design question (see above). #22248 — product/feature gap.

**Apache Druid** — every bug checked is claimed (see scorecard). Free leftovers: **#21317** flaky test (`Contributions Welcome`, Flaky test; 0 open-PR mentions, merged not deep-checked), **#21182** proposal `sys.unused_segments`, **#20999** basic-security API cleanup, **#20963** JDK CVE image rebuild. None is a good first PR; Druid is a Java/React fit so it's worth re-scanning in a week.

**Apache Pinot** — 8 fresh issues checked, all have PRs; #20547 is the only one without (3 comments, unread). 413 open PRs means a fresh-issue race.

**Jmix** — 12+ tempting `size: S` Java issues (#6119 MySQL unique message, #6115 report JSON, #6112 Video/Audio components, #6099 JPQL sort, #6098 sessions view…) — **but the repo README says it does not accept pull requests** (it is a copy of Jmix's private repo; only `jmix-framework/jmix-translations` accepts PRs). Its UI is Vaadin Flow, not React anyway.

**Camunda 8** — Java + React monorepo, active, but the fresh GitHub flow is internal `kind/task` / `[aw]` agent-workflow tickets and Optimize feature tasks ("Serve the compare models table…") that read like assigned sprint work. No clean external starter verified; gates not read. Watch only.

**JHipster generator** — `generator-jhipster` is TypeScript/Yeoman; it generates Java + React apps but you'd be writing TS. Fresh unassigned: #36801 (JDL entity not listed silently ignored, 6 Dec, `area: triage`, c=1), #36520 (c=5). Not claim-checked; wrong stack for this slice.

**OpenMRS / DHIS2** — their backends are Java and frontends React, but **no fresh GitHub issues** in `openmrs-core`, `openmrs-esm-core` or `dhis2-core` (20 Nov–25 Dec). OpenMRS org-wide fresh issues were docs + an Angular forms repo (`openmrs-ngx-formentry`); DHIS2 work lives in **Jira**. Not a GitHub-issue lane right now.

**Hilla (Vaadin), OpenSearch/Dashboards, Spring Modulith/Boot** — see scorecard: no free starter today. Vaadin Flow/Hilla is the nearest "Java + React/TS" framework lane; 0 fresh issues in Hilla this month.

**Fineract / OFBiz / Tomcat / Wicket / Struts / Tapestry** — JSP/Java-enterprise; **not searched in this pass** because they are Jira/mailing-list/Bugzilla driven rather than GitHub-issue driven (Fineract: 0 GitHub issues, per the earlier JVM scout). Treat as background, not as verified rejections.

---

## Best place to start + JSP reality

**Order of attack (25 Dec 2026):**
1. **OpenMetadata #41687** — the only place where a *React/TS* bug sits on a *Java* backend in this slice, filed today, with a clean 0-comment/no-PR check. Cost: a full OM 2.1.2 stack to reproduce. Comment on the issue first: "Is this accepted? It's not in the Shipping project — could you add it / confirm it's not by design (no ADR covers it)?" Then code. Backup: #41688 (clearer server-side investigation) — skip #41689 until permissions are confirmed.
2. **Keycloak #56572** (or **#56557** if you prefer an S-sized logging change) — cleanest *process*: an existing issue, no project-board gate, and an explicit AI policy that still lets you use agents (disclose). DCO `--signoff` on every commit, one squashed commit, max 2 open PRs as a new contributor. The SAML PKCS12 regression is the higher-value fix and has no claimant at all.
3. **DataHub #22400** — if you want deeper Java (aspect validation, batching, Rest.li). Comment with the choice you propose before writing code. #22176 only after a maintainer says yes.

**If only one:** **OpenMetadata #41687**. It is the most literal "Java backend + React frontend" repo with a genuinely free, same-day, front-end bug; the risk is triage + repro cost. **If you want the safest merge odds:** **Keycloak #56572** (no comments, no claimant, no project gate, DCO is easy to satisfy).

**JSP-specific reality (for expectations):** I found **no active, GitHub-issue-friendly, JSP-fronted product** in this pass. JSP/J2EE's open-source life is in maintenance-mode trackers (by reputation, not re-verified issue-by-issue here): Apache Tomcat/Jetty (JSP/Servlet containers → Jira/dev mailing lists), Apache OFBiz (FreeMarker widgets → Jira), Wicket/Tapestry/Struts (Jira, mirrors only), PrimeFaces/JSF (server-side Java UI, but its repo is a JS/TS component library). Jmix Flow (Vaadin) gives server-rendered HTML for Java, but accepts no PRs. So the realistic OSS lane is **Java (Spring/Dropwizard/Quarkus) backend + React/TS UI** — exactly OpenMetadata, Keycloak, DataHub; keep JSP for the bank's internal apps. Also note: many Java/J2EE repos route work through **Jira or mailing lists** (Fineract, DHIS2, OpenMRS backend, OFBiz) — GitHub issues are the exception, so the GitHub-issue check above matters more than raw repo popularity.

---

## Evidence & caveats

- **Repo facts (25 Dec 2026, GitHub API):** OpenMetadata 16,179★, Apache-2.0, last commit 25 Dec 10:59 UTC (`Fixes 9840: Merge a migrated incident's status history into its task i…`), release 2.1.2 16 Dec; Keycloak 38,741★, Apache-2.0, commit 23 Dec 18:57 UTC, release 26.8.4 21 Dec; DataHub 13,151★, Apache-2.0, commit 24 Dec 17:57 UTC, release v1.10.0 11 Dec.
- **Stack files:** OM `pom.xml` (source/target 21, dropwizard 5.0.2) + `openmetadata-ui/src/main/resources/ui/package.json` (react ^18.2.0, TS 5.9.3, vite ^8.4.4); Keycloak `pom.xml` (`java.server.minimum.version` 21) + `js/apps/admin-ui/package.json` (react ^19.3.1, vite ^7.3.5) + `docs/building.md`; DataHub `build.gradle` (`jdkVersionDefault = 25`) + `datahub-web-react/package.json` (react ^17.0.0, TS ^6.0.3, vite ^6).
- **Gates:** read [OM CONTRIBUTING](https://github.com/open-metadata/OpenMetadata/blob/main/CONTRIBUTING.md), [Keycloak CONTRIBUTING](https://github.com/keycloak/keycloak/blob/main/CONTRIBUTING.md), [DataHub docs/CONTRIBUTING.md](https://github.com/datahub-project/datahub/blob/master/docs/CONTRIBUTING.md). No CLA found in any of the three; Keycloak requires DCO + AI disclosure; OM requires the issue to be in the "Shipping" project; DataHub sends feature requests to its own portal. Not legal advice.
- **Claim-check coverage:** OM all 160 open PRs + merged 21–25 Dec; Keycloak all 765 open + merged 3–23 Dec; DataHub all 984 open + merged 8–24 Dec; Druid 117 open; Pinot has 413 open but only the newest 300 were fetched/grepped. Timeline cross-refs checked for every recommended issue. Merged coverage is only the last 200 PRs; a PR older than that could in theory already fix a bug without referencing the issue.
- **Not verified:** whether the OM fresh issues survive triage (they are hours old); full Keycloak/OM/Druid/Pinot gate texts beyond the greps; Camunda/OpenSearch gates; JHipster claim checks; Android/other repos of OpenMRS, DHIS2.
- **Action taken:** none beyond read-only GitHub API/raw file reads. No comments, claims, pushes or clones. The only file written is this one.

*Last updated: 25 Dec 2026, 21:45 IST.*
