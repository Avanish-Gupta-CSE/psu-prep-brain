# Python / AWS / Observability / K8s / Azure — OSS Contribution Research

> **Lead's second-pass note (22 Dec 2026):** the issue counts and "best first PR" picks below are from the first research pass (open + unassigned). A follow-up claim check found many of those issues already claimed by **linked PRs or comment threads**. Do **not** act on a specific issue below without checking [`AVAILABILITY-CHECK.md`](AVAILABILITY-CHECK.md); the corrected, availability-aware shortlist is [`PROJECT-SHORTLIST.md`](../PROJECT-SHORTLIST.md) §2.


**Verified:** 22 Dec 2026 (IST) · **Slice:** Python + AWS/cloud tooling, observability (ELK, Datadog, OpenTelemetry), Kubernetes/DevOps, Azure Pipelines
**For:** Avanish Kumar Gupta — 26, Software Developer (UCO Bank, Kolkata), ~4–6 h/week; JS/TS/Node, Python, Java/Spring Boot, React, AWS (SES/S3/EKS), Docker/K8s, ELK/Datadog, Azure Pipelines.
**Output:** ranked Top 5 (Tier A) + 35 more assessed, with verified open starter issues.

---

## Method (what "verified" means here)

- **Health signals** scraped 22 Dec 2026 (~16:20–16:40 UTC) from each repo page (stars, detected licence, archived flag), `commits.atom` (last default-branch commit) and `releases.atom` (latest release). Stars are rounded; licence labels are GitHub's detection, not legal advice.
- **Live issues** come from the GitHub issue-search API with `is:issue is:open`, the label shown, `sort=updated&per_page=10`; I recorded the returned state, labels, assignees and comment counts. Issue HTML pages were **not** opened individually; search state can lag by seconds–minutes. Re-check before starting.
- **Starter labels** were read from `/repos/{o}/{r}/labels?per_page=100` for moto, dd-trace-py, opentelemetry-java-instrumentation and powertools; for the rest, label names are those returned on the live issues (counts are `total_count` for that exact label).
- **Contributor docs** fetched from `raw.githubusercontent.com` where listed under Sources. Everything not directly observed is marked **n/v** (not verified) — do not treat it as fact.
- Core API use stopped after the lead's budget warning; remaining checks used raw files, repo HTML/atom and the search bucket. **No issue or label check was skipped silently** — "n/v" means not checked.

**Ranking rule:** verified live starter supply × skill fit × onboarding cost. Star count alone did not decide anything.

### Headline findings

1. **LocalStack is no longer contributable.** `localstack/localstack` (65.1k★) is **archived / public archive since 23 Mar 2026**, read-only, last commit 23 Mar 2026, last release v4.14.0 (26 Feb 2026). Archive notice: *"This repository was archived by the owner on Mar 23, 2026. It is now read-only."* It is replaced commercially by LocalStack for AWS (free Hobby plan); issues moved to org Discussions. → dropped from the Top 5.
2. **Two candidate names were stale:** `aws/aws-lambda-powertools-python` → 404, now **`aws-powertools/powertools-lambda-python`** (3,307★, MIT-0); `keda/keda` → 404, now **`kedacore/keda`** (10,793★). Both assessed under the new names.
3. **Best fresh starter supply in this slice:** Kyverno (three unassigned GFIs created 21 Dec 2026), Argo Workflows (#18170 created 21 Dec 2026), Trivy (Nov 2026), Airflow (Nov–Dec 2026), OTel Collector Contrib (Oct–Dec 2026).
4. **Moto, the best pure Python/AWS fit, has zero open starter-labeled issues today** (`good first issue` and `need-help` labels exist; both queries returned 0 open with 43 issues open in total). Its route in is self-directed tests/bugs — see §4.
5. **Top 5:** Argo Workflows · Kyverno · OpenTelemetry Java Instrumentation · Moto · Apache Airflow → spans K8s, observability and Python/AWS.

---

## Summary table — all assessed projects

`GFI` = open issues labelled `good first issue`. Dates are 2026. `n/v` = not verified this session. `B*`/`C*` = health-only scan, starter labels not checked.

| Project (★) | Stack | Why Avanish | Starter signal (22 Dec) | Health (licence · commit · release) | Tier |
|---|---|---|---|---|---|
| argoproj/argo-workflows (17.2k) | Go, React/TS, K8s | K8s workflow engine; S3 artifacts; agent/CI pipelines | 15 GFI; fresh unassigned Dec 21 | Apache-2.0 · 22 Dec · v4.1.8 18 Dec | **A #1** |
| kyverno/kyverno (8.5k) | Go, K8s, CEL | Policy-as-code / admission control for EKS | 11 GFI; 3 unassigned created Dec 21 | Apache-2.0 · 22 Dec · v1.20.1-rc.1 18 Dec | **A #2** |
| open-telemetry/opentelemetry-java-instrumentation (2.7k) | Java, Spring Boot | OTel Java agent/starter = Java + observability overlap | 10 "contribution welcome"; 0 GFI open | Apache-2.0 · 22 Dec · v2.34.0 18 Nov | **A #3** |
| getmoto/moto (8.8k) | Python, AWS | AWS emulation in pytest; S3/SES/SQS/ECS/DynamoDB | **0 GFI**, 0 need-help; 43 open, labels exist | Apache-2.0 · 21 Dec · 5.2.7 7 Dec | **A #4** |
| apache/airflow (48.0k) | Python, K8s provider | Python orchestration; KPO/K8s bugs; MCP/agent docs | 94 GFI; several fresh unassigned | Apache-2.0 · 22 Dec · providers 20 Dec | **A #5** |
| aws/aws-cdk (13.0k) | TypeScript, AWS | AWS IaC in TS; effort/small labels; cloud depth | 42 GFI; 3 unassigned effort/small | Apache-2.0 · 22 Dec · v2.279.0 11 Dec | B |
| open-telemetry/opentelemetry-collector-contrib (5.1k) | Go | OTel pipelines; direct ELK/Datadog-adjacent | 11 GFI; 3 unassigned (Oct–Dec) | Apache-2.0 · 22 Dec · v0.167.0 10 Dec | B |
| aquasecurity/trivy (41.3k) | Go | Cloud/K8s security scanning, misconfig, Docker | 7 GFI; 2 unassigned Nov | Apache-2.0 · 22 Dec · v0.77.0 1 Dec | B |
| helm/helm (30.8k) | Go, K8s | K8s packaging; only a few starter slots | 8 GFI; 3 unassigned | Apache-2.0 · 22 Dec · v4.3.3 10 Dec | B |
| argoproj/argo-cd (24.9k) | Go, React, K8s | GitOps; CLI + React UI issues | 36 GFI; #29031 unassigned Aug | Apache-2.0 · 22 Dec · v3.7.0-rc1 16 Dec | B |
| aws-powertools/powertools-lambda-python (3.3k) | Python, AWS | Lambda utilities; direct Python/AWS | 2 GFI **both assigned**; 4 help wanted | MIT-0 · 22 Dec · v3.42.1 16 Dec | B |
| opensearch-project/OpenSearch-Dashboards (2.2k) | TS, React | Kibana-like UI; ELK domain + React | 82 GFI; **0 created since 22 Dec 2025** | Apache-2.0 · 22 Dec · 2.19.9 14 Dec | B |
| apache/superset (76.1k) | Python, TS | BI dashboards; Python + React | 2 GFI; #47685 unassigned Dec 16 | Apache-2.0 · 22 Dec · 20 Dec | B |
| kedacore/keda (10.8k) | Go, K8s | K8s autoscaling; Azure Pipelines scaler bug | 9 GFI; mostly assigned | Apache-2.0 · 21 Dec · v2.21.2 16 Dec | B |
| dapr/dapr (26.3k) | Go, K8s | Distributed app runtime | 58 GFI; several unassigned, older | Apache-2.0 · 22 Dec · v1.19.3 2 Dec | B |
| elastic/kibana (21.5k) | TS, React | Exact ELK UI; heavy repo | 96 GFI; 1 fresh (Mar) | Other (Elastic) · 22 Dec · 21 Dec | B |
| SigNoz/signoz (32.9k) | Go, TS | OTel-native observability | 7 GFI; all assigned | Other · 22 Dec · v0.156.0 17 Dec | B |
| pytest-dev/pytest (15.0k) | Python | Python testing craft; low domain fit | 1 GFI, assigned | MIT · 22 Dec · 10.0.0.dev0 30 Oct | B |
| aws/aws-cli (17.4k) | Python | AWS CLI; v1 source, v2 ships separately (n/v) | n/v | Other · 22 Dec · 2.44.6 21 Dec | B |
| boto/boto3 (10.0k) | Python | AWS SDK; generated-code heavy | n/v | Apache-2.0 · 21 Dec · 1.45.6 21 Dec | B |
| elastic/elasticsearch (79.7k) | Java | Search/analytics engine | n/v | Other (Elastic) · 22 Dec · 9.5.9 22 Dec | B* |
| opensearch-project/OpenSearch (14.2k) | Java | Search engine (ELK alternative) | n/v | Apache-2.0 · 21 Dec · 2.19.9 16 Dec | B* |
| dagster-io/dagster (16.6k) | Python | Data orchestration; Python | n/v | Apache-2.0 · 21 Dec · 1.13.35 18 Dec | B* |
| grafana/grafana (78.7k) | Go, TS | Dashboards/observability; huge | n/v | AGPL-3.0 · 22 Dec · 13.4.1 22 Dec | B* |
| DataDog/dd-trace-java (741) | Java | Datadog APM for Java | n/v | Apache-2.0 · 22 Dec · 1.70.0 15 Dec | B* |
| DataDog/dd-trace-js (841) | JS/TS | Datadog APM for Node | n/v | Other · 22 Dec · 6.32.0 21 Dec | B* |
| opencost/opencost (6.9k) | Go, K8s | K8s cost visibility | n/v | Apache-2.0 · 18 Dec · v1.122.0 17 Dec | B* |
| open-telemetry/opentelemetry-js (3.6k) | TS | OTel JS SDK | n/v | Apache-2.0 · 18 Dec · v3.2.0 16 Dec | B* |
| aws/aws-sdk-js-v3 (3.7k) | TS | AWS SDK for JS; generated | n/v | Apache-2.0 · 21 Dec · v3.1195.0 21 Dec | B* |
| astral-sh/ruff (52.1k) | Rust | Linter; not his stack | n/v | MIT · 22 Dec · 0.17.8 17 Dec | C* |
| microsoft/azure-pipelines-tasks (3.7k) | TS | Only Azure Pipelines surface in slice; no starter path | 0 GFI | MIT · 22 Dec · v284 18 Dec | C |
| open-policy-agent/opa (12.6k) | Go | Policy engine; no starter queue | 0 GFI | Apache-2.0 · 21 Dec · v1.23.3 16 Dec | C |
| kubernetes/minikube (32.3k) | Go, K8s | Local K8s; starter issues stale/assigned | 13 GFI; mostly stale/assigned | Apache-2.0 · 21 Dec · v1.39.0 2 Sep | C |
| fastapi/fastapi (105.7k) | Python | Web framework; no starter queue | 0 GFI | MIT · 22 Dec · 0.168.4 21 Dec | C |
| pydantic/pydantic (30.1k) | Python | Validation; no starter queue | 0 GFI | MIT · 18 Dec · 2.14.4 19 Nov | C |
| DataDog/dd-trace-py (656) | Python | Datadog APM Python; no starter labels | 0 GFI; no starter labels | Other · 22 Dec · 4.19.0rc1 18 Dec | C |
| DataDog/datadog-agent (3.8k) | Go | Datadog agent; no starter queue | 0 GFI | Apache-2.0 · 22 Dec · n/v | C |
| getsentry/sentry (46.0k) | Python, TS | Error tracking; starter issues stale | 3 GFI, all "Waiting for: Product Owner" | Other · 22 Dec · 22 Dec | C |
| localstack/localstack (65.1k) | Python | AWS emulator — **archived** | n/a (read-only) | Other (Apache-2.0 + EULA) · 23 Mar 2026 · v4.14.0 26 Feb | **C — dropped** |

---

## Ranked Top 5 (Tier A)

### 1. argoproj/argo-workflows — Kubernetes workflow engine (Go + React UI)

Kubernetes-native workflow engine (DAGs/steps, artifacts, cron, events) used for CI, data and increasingly AI-agent pipelines. **Why Avanish:** Docker/K8s and S3 experience map straight onto artifact handling (S3 bug #14792); the UI is React/TypeScript, so #15068 is a first-class React contribution surface — rare in this slice. It is also the closest OSS adjacency to "AI agents + personal scrum board": workflows-as-code for repeatable agent/test jobs. **Health:** 17,171★, Apache-2.0, last commit 22 Dec 2026, v4.1.8 (18 Dec 2026), 15 open GFI. **Onboarding:** Go + Make; `docs/CONTRIBUTING.md` (fetched) says to raise an issue, pick a good-first issue or triage bugs, and read the architecture overview; CNCF community roles. Exact Go version, build commands and CLA mechanism: **n/v**. **Risks:** large Go controller; e2e needs a K8s cluster; many 2021–2024 issues linger; brand-new #18170 already has 1 comment, so claim early. **Best first:** #18170 (S), then #14792 (S3 artifacts) or #15068 (UI). **Links:** [repo](https://github.com/argoproj/argo-workflows) · [CONTRIBUTING](https://github.com/argoproj/argo-workflows/blob/main/docs/CONTRIBUTING.md) · [GFI filter](https://github.com/argoproj/argo-workflows/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)

| Issue (verified open, unassigned) | Labels | Created → updated | Effort | What you'd learn |
|---|---|---|---|---|
| [#18170 — Artifact GC pods get the instance ID under the wrong label key](https://github.com/argoproj/argo-workflows/issues/18170) | good first issue | 21 Dec → 21 Dec 2026 (1 comment) | S | K8s labels/selectors, artifact GC controller, Go + unit test |
| [#14792 — Mounted S3 artifact permissions are not consistent when disabling archivation](https://github.com/argoproj/argo-workflows/issues/14792) | good first issue, area/artifacts | 27 Aug 2025 → 15 Oct 2026 (6 comments) | M | S3 artifact repo, pod security/permissions, K8s volumes |
| [#17666 — Build the expression env once per template Replace, not once per `{{=...}}` tag](https://github.com/argoproj/argo-workflows/issues/17666) | good first issue, help wanted, area/controller, area/templating | 27 Nov → 27 Nov 2026 (3 comments) | M | Go templating internals, controller performance, benchmarking |
| [#15068 — UI: Input parameters that aren't workflow arguments are not shown automatically](https://github.com/argoproj/argo-workflows/issues/15068) | type/regression, good first issue, area/ui | 24 Nov 2025 → 27 Oct 2026 (1 comment) | M | React/TS UI, Argo UI data flow, Playwright-style tests (n/v) |

### 2. kyverno/kyverno — Kubernetes policy engine (Go, CEL, Chainsaw)

Kubernetes-native policy engine for admission control, validation/mutation/generation, CEL policies and a CLI. **Why Avanish:** EKS/K8s plus policy-as-code is high-leverage platform work (guardrails, cost/security policy) and a natural next step from Docker/K8s; the freshest starter batch is CI/e2e-test hygiene in Chainsaw YAML, so you can contribute without deep Go first. **Health:** 8,468★, Apache-2.0, commit 22 Dec 2026, v1.20.1-rc.1 (18 Dec 2026), 11 open GFI. **Onboarding:** CONTRIBUTING (fetched) says maintainers tag `good first issue`; test with Kyverno CLI and add a conformance/e2e manifest; substantial changes start as a KDP design proposal; `make check-perf` runs post-merge for CEL paths. CLA/DCO not stated in the fetched file: **n/v**; Go version/build time **n/v**. **Risks:** the 21 Dec batch is small test/CI work and may be claimed quickly; #19384 carries `triage:decision`; Kyverno often assigns several people to one issue; e2e needs a cluster. **Best first:** #19382 (Chainsaw timeouts), then #19385. **Links:** [repo](https://github.com/kyverno/kyverno) · [CONTRIBUTING](https://github.com/kyverno/kyverno/blob/main/CONTRIBUTING.md) · [GFI filter](https://github.com/kyverno/kyverno/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)

| Issue (verified open, unassigned) | Labels | Created → updated | Effort | What you'd learn |
|---|---|---|---|---|
| [#19382 — test: set chainsaw cleanup and delete timeouts in all conformance suites](https://github.com/kyverno/kyverno/issues/19382) | good first issue, kind/e2e-tests, flaky-test | 21 Dec → 21 Dec 2026 (2 comments) | S | Chainsaw test config, e2e flake reduction, Kubernetes policy tests |
| [#19385 — test: fix shared names and tight timeouts in flaky conformance tests](https://github.com/kyverno/kyverno/issues/19385) | good first issue, kind/e2e-tests, flaky-test | 21 Dec → 21 Dec 2026 (1 comment) | S | Test isolation/naming, Chainsaw, CI debugging |
| [#19384 — CI: retry network-dependent E2E setup steps](https://github.com/kyverno/kyverno/issues/19384) | good first issue, kind/ci, kind/e2e-tests, triage:decision | 21 Dec → 22 Dec 2026 (4 comments) | S | GitHub Actions reliability; `triage:decision` means confirm scope first |

### 3. open-telemetry/opentelemetry-java-instrumentation — OTel Java agent + Spring Boot starter

OpenTelemetry auto-instrumentation Java agent and Spring Boot starter — the layer that produces traces/metrics/logs for backends such as Datadog, Elastic or SigNoz that you already use. **Why Avanish:** the tightest Java/Spring Boot + observability overlap in the pool; understanding instrumentation makes you better at debugging real APM pipelines. **Health:** 2,679★, Apache-2.0, commit 22 Dec 2026, v2.34.0 (18 Nov 2026); labels `contribution welcome` (10 open), `good first issue` (exists, **0 open**), `contribfest`. **Onboarding:** CONTRIBUTING (fetched) requires **Java 25** to build and run tests; Gradle (`./gradlew assemble`); the full build/CI is heavy. **Risks:** no open GFI — most `contribution welcome` items are "new instrumentation" (L); bytecode/muzzle/indy complexity; review cycles; CNCF CLA not stated in fetched docs (**n/v**). **Best first:** #14395 (Spring Cloud Gateway route info in the spring-boot-starter) — M, direct Spring fit; then #14628 (Quartz spans). **Links:** [repo](https://github.com/open-telemetry/opentelemetry-java-instrumentation) · [CONTRIBUTING](https://github.com/open-telemetry/opentelemetry-java-instrumentation/blob/main/CONTRIBUTING.md) · [contribution-welcome filter](https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues?q=is%3Aissue+is%3Aopen+label%3A%22contribution+welcome%22)

| Issue (verified open, unassigned) | Labels | Created → updated | Effort | What you'd learn |
|---|---|---|---|---|
| [#14395 — get route info in spring-cloud-gateway with opentelemetry-spring-boot-starter](https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues/14395) | enhancement, contribution welcome | 8 Aug 2025 → 16 Nov 2026 (3 comments) | M | Spring Cloud Gateway internals, OTel span attributes, Spring Boot starter |
| [#14628 — Expose spans or span attributes for Quartz internal states](https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues/14628) | enhancement, contribution welcome | 11 Sep 2025 → 2 Jul 2026 (1 comment) | M | Quartz scheduler instrumentation, OTel semantics, Java agent |
| [#19888 — Support for Apache Storm Topology](https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues/19888) | enhancement, contribution welcome, new instrumentation | 27 Aug → 18 Dec 2026 (7 comments) | L | Designing a new instrumentation module, tests, maintainer review |
| [#14579 — Add instrumentation for Spring Cloud GCP](https://github.com/open-telemetry/opentelemetry-java-instrumentation/issues/14579) | enhancement, contribution welcome, new instrumentation | 4 Sep 2025 → 15 Sep 2026 (8 comments) | L | New instrumentation end-to-end; Java agent build/muzzle |

### 4. getmoto/moto — AWS service mocks for Python tests

Python library that emulates AWS APIs (S3, SES, SQS, DynamoDB, ECS, SSM …) so applications can be tested without real AWS; every service is a Python module with its own tests. **Why Avanish:** the closest match to his actual AWS (S3/SES) + Python/pytest skills; small, self-contained service fixes are ideal for repeatable 4–6 h/week PRs and keep AWS API knowledge sharp. **Health:** 8,777★, Apache-2.0, commit 21 Dec 2026, v5.2.7 (7 Dec 2026); 43 open issues. **Starter signal — honest:** `good first issue` and `need-help` labels exist, but **both searches returned 0 open issues** on 22 Dec 2026. No curated starter queue; treat docs/tests as entry. **Onboarding:** CONTRIBUTING (fetched) → docs.getmoto.org contributing; `make init`, `make test`, `make lint`, `make format`; first Lambda tests may pull Docker images. CLA/DCO **n/v**. **Risks:** unlabeled, self-directed issues; confirm a maintainer wants a PR before investing; huge service surface; high issue velocity means bugs can be fixed fast. **Best first:** add a failing test + fix for a recent unlabeled bug in a service you know (table below), after commenting on the issue. **Links:** [repo](https://github.com/getmoto/moto) · [CONTRIBUTING](https://github.com/getmoto/moto/blob/master/CONTRIBUTING.md) · [contributing docs](https://docs.getmoto.org/en/latest/docs/contributing)

**No labelled starter issues are open.** Recent open, unassigned issues verified via search (newest first; **unlabeled, not maintainer-blessed starter tasks** — comment first; effort is my estimate):

| Issue (verified open, unlabeled, unassigned) | Labels | Created → updated | Effort | What you'd learn |
|---|---|---|---|---|
| [#10700 — ecs: list_task_definitions ignores maxResults and sort](https://github.com/getmoto/moto/issues/10700) | — (none) | 11 Dec → 11 Dec 2026 | S | ECS mock, pagination semantics, pytest fixtures |
| [#10713 — SSM: describe_parameters returns an empty list for a KeyId filter without values](https://github.com/getmoto/moto/issues/10713) | — (none) | 12 Dec → 12 Dec 2026 | S | SSM parameter filters, AWS response shapes, botocore parsing |
| [#10723 — S3 GetObjectAttributes omits ObjectParts for completed multipart uploads](https://github.com/getmoto/moto/issues/10723) | — (none) | 16 Dec → 16 Dec 2026 | M | S3 multipart internals, XML API fidelity, tests |
| [#10725 — DynamoDB get_item raises StopIteration for a key with a null value](https://github.com/getmoto/moto/issues/10725) | — (none) | 16 Dec → 17 Dec 2026 | M | DynamoDB item encoding/decoding, regression tests |

### 5. apache/airflow — Python workflow orchestration (incl. Kubernetes provider)

Python orchestrator for DAGs, scheduling and providers (Kubernetes, Azure, Snowflake, Databricks …) — the mental model behind automation pipelines, and now a place where agent/MCP tooling is being documented (#79263). **Why Avanish:** Python + KubernetesJobOperator bugs (#76325, #58968) + Azure provider (#76711) + MCP/agent docs (#79263): one project touching Python, K8s and Azure. **Health:** 48,042★, Apache-2.0, commit 22 Dec 2026, providers release 20 Dec 2026; **94 open GFI**, several freshly updated and unassigned. **Onboarding:** big monorepo with a Docker/Breeze-based dev environment (not re-verified today; **n/v**); root `CONTRIBUTING.md` returned 404 on 22 Dec 2026, so follow the contributing docs linked from the repo README (**n/v**); ASF CLA/DCO **n/v**. **Risks:** heavy CI and dev setup; many old GFIs; provider vs core layout; several contributors per issue. **Best first:** #76325 (KPO logs bug, M) or #79263 (docs, S, agent/MCP). **Links:** [repo](https://github.com/apache/airflow) · [GFI filter](https://github.com/apache/airflow/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)

| Issue (verified open, unassigned) | Labels | Created → updated | Effort | What you'd learn |
|---|---|---|---|---|
| [#76325 — KubernetesJobOperator (deferrable): `get_logs=True` writes no pod logs when the Job fails](https://github.com/apache/airflow/issues/76325) | kind:bug, good first issue, provider:cncf-kubernetes | 2 Nov → 18 Dec 2026 (4 comments) | M | Python + K8s job logs, deferrable operators, Airflow provider tests |
| [#79263 — Document using Unity Ontology tools from Airflow agents with DatabricksUnityMCPToolset](https://github.com/apache/airflow/issues/79263) | area:providers, kind:feature, good first issue, provider:databricks | 17 Dec → 19 Dec 2026 (3 comments) | S | Airflow docs, AI-agent/MCP tooling, Databricks provider |
| [#66619 — Improve error messages for Snowflake operators to include query and context](https://github.com/apache/airflow/issues/66619) | area:providers, kind:feature, good first issue, provider:snowflake | 9 May → 19 Dec 2026 (11 comments) | S/M | Python exception design, provider tests, review etiquette |
| [#76711 — PowerBI - wait for current refresh finish](https://github.com/apache/airflow/issues/76711) | provider:microsoft-azure, kind:feature, good first issue | 8 Nov → 19 Dec 2026 (3 comments) | M | Azure provider, API polling, Azure Pipelines-adjacent Azure knowledge |

---

## Best first PR for Avanish

**Pick: [argoproj/argo-workflows #18170](https://github.com/argoproj/argo-workflows/issues/18170) — "Artifact GC pods get the instance ID under the wrong label key".**
Created and updated 21 Dec 2026, unassigned, label `good first issue`, 1 comment. Small, self-contained bug in the artifact-GC path; it lands in the #1-ranked project and teaches K8s label/selector handling plus the Argo controller, while your S3/artifact context makes the follow-up #14792 natural. Fresh and narrow enough to fit a 4–6 h week; **S** is my estimate from the title (no maintainer size label) — confirm in the thread. Before coding: read the 1 comment, state you're taking it, reproduce with a unit test.

- **Runner-up (Python + K8s, best long-term fit):** [apache/airflow #76325](https://github.com/apache/airflow/issues/76325) — KPO `get_logs` bug; block ~2 sessions for Airflow's dev env.
- **Fastest low-code win:** [kyverno #19382](https://github.com/kyverno/kyverno/issues/19382) — Chainsaw timeout configuration, no Go needed.
- **Do not start with:** OTel Java "new instrumentation" issues (L, Java 25/bytecode), or moto unlabeled bugs before a maintainer confirms they want a PR.
- **If you want pure Python/AWS only:** go straight to moto: pick #10700/#10713, add a failing pytest, then fix — but expect less hand-holding because there is no starter label.

### If you want… → start here

| Goal | Project | First issue |
|---|---|---|
| K8s + React/TS + S3 artifacts | argo-workflows | #18170 (S) then #15068 (React UI) |
| K8s policy / platform guardrails | kyverno | #19382 (S) |
| Java/Spring + observability depth | otel-java-instrumentation | #14395 (M) |
| Python + AWS API fluency | moto | #10700 (S, unlabeled) |
| Python + K8s orchestration + AI agents | airflow | #76325 (M) / #79263 (S docs) |

---

## Next assessed — Tier B/C one-liners (why not Top 5)

- **aws/aws-cdk** — B; 42 GFI with rare `effort/small` labels and unassigned #37797 (aws-logs false positive CloudFormation warning), #35632 (s3-deployment log group); Node ≥20, Yarn 1, full build ~20 min (CONTRIBUTING fetched); strong runner-up if you want TS + AWS, but monorepo/jsii review is heavier than moto for the same domain.
- **opentelemetry-collector-contrib** — B; best pure-observability starter supply (11 GFI; unassigned #53747 prometheusremotewrite config, #51845 kafka receiver, #52509 k8sattributes semconv), all Go and spread across modules; `make` + chloggen workflow (CONTRIBUTING fetched); a good step up after OTel Java.
- **aquasecurity/trivy** — B; 41.3k★, 7 GFI, fresh unassigned #11715 and #11733 (Nov 2026, ARM misconfiguration scanners); Go, security scanning; narrower fit than observability.
- **helm/helm** — B; 8 GFI only, #31924 (htpasswd algorithm param, unassigned, Mar 2026) is the pick; Go; few starter slots.
- **argoproj/argo-cd** — B; 36 GFI, #29031 CLI pending-resource limit (unassigned, created Aug 2026); huge Go+React repo; sensible alternative if GitOps is the goal, but argo-workflows has fresher starter issues.
- **aws-powertools/powertools-lambda-python** — B; 3.3k★ MIT-0, very active; only 2 GFI and **both were assigned** on 22 Dec; 4 help-wanted (2 need RFC/customer feedback); `uv` + `make dev`, `make pr` (CONTRIBUTING fetched). Good repo, wrong moment for starter slots.
- **OpenSearch-Dashboards** — B; 82 GFI but **none created in the last 12 months** (top hits are 2021–2024, some updated Nov 2026); TS/React + ELK domain is a great fit, yet starter pipeline is stale and the build is heavy.
- **apache/superset** — B; 76k★ Python+TS; only 2 GFI, one fresh unassigned #47685 (backend uniqueness pre-check, Dec 16 2026); small pool.
- **kedacore/keda** — B; 9 GFI, mostly assigned; unassigned #5573 (Azure Pipelines license-count bug) is from 2024; KEDA fits K8s but starter supply is thin.
- **dapr/dapr** — B; 58 GFI, several unassigned (e.g. #7487 error standardization, #7326 sidecar readiness) but older; active Go/K8s runtime.
- **elastic/kibana** — B; exact ELK stack + TS/React; 96 GFI, only #256090 (Mar 2026, FIPS UUID migration) fresh; Elastic "Other" licence, very large monorepo, heavier than OpenSearch-Dashboards.
- **SigNoz/signoz** — B; OTel-native observability, 32.9k★; all 7 GFI were assigned on 22 Dec; keep watching.
- **pytest-dev/pytest** — B; only 1 GFI, already assigned; excellent Python craft but not his cloud/observability domain.
- **aws/aws-cli, boto/boto3** — B; very active releases, but CLI v2 source is not in the public repo (n/v — verify) and boto3 is generated-code heavy; lower code-PR leverage.
- **microsoft/azure-pipelines-tasks** — C; the only Azure Pipelines surface here, but 0 open GFI on 22 Dec and task maintenance is low-guidance; use Azure knowledge as a differentiator elsewhere (e.g. KEDA's Azure Pipelines scaler issue #5573).
- **kubernetes/minikube** — C; 13 GFI mostly stale/assigned; latest v1.39.0 (2 Sep 2026); slower starter flow.
- **fastapi, pydantic, opa, datadog-agent** — C; 0 open GFI on 22 Dec; enormous or specialist codebases with no curated on-ramp.
- **DataDog/dd-trace-py** — C; labels list (first 100) shows **no starter labels**; 0 GFI; complex agent code; CLA n/v.
- **getsentry/sentry** — C; 3 GFI, all `Waiting for: Product Owner`, older issues.
- **localstack/localstack** — C/dropped; archived 23 Mar 2026, read-only; no OSS contributions possible.
- **Health-only scans (no starter verdict; labels n/v):** elasticsearch, OpenSearch, grafana, dagster, dd-trace-java, dd-trace-js, opencost, otel-js, aws-sdk-js-v3, ruff. They are active (see summary), but I did not check their starter labels; do not infer "no starter issues" from this report.
- **Not checked:** Apache SkyWalking and Backstage were in the broader brief but not the lead's final candidate pool — not assessed this session.

---

## Sources (fetched 22 Dec 2026)

**Repo health (HTML + atom feeds):** `https://github.com/{owner}/{repo}`, `.../commits.atom`, `.../releases.atom` for all 39 repos in the summary table; e.g. [moto](https://github.com/getmoto/moto), [argo-workflows](https://github.com/argoproj/argo-workflows), [kyverno](https://github.com/kyverno/kyverno), [otel-java-instrumentation](https://github.com/open-telemetry/opentelemetry-java-instrumentation), [airflow](https://github.com/apache/airflow). LocalStack archive notice read from the [localstack repo page](https://github.com/localstack/localstack) and the moved-repo 404s checked via `https://github.com/aws/aws-lambda-powertools-python` → [aws-powertools/powertools-lambda-python](https://github.com/aws-powertools/powertools-lambda-python), `https://github.com/keda/keda` → [kedacore/keda](https://github.com/kedacore/keda).

**Contributor docs fetched raw:**
- https://raw.githubusercontent.com/getmoto/moto/master/CONTRIBUTING.md
- https://raw.githubusercontent.com/argoproj/argo-workflows/main/docs/CONTRIBUTING.md
- https://raw.githubusercontent.com/kyverno/kyverno/main/CONTRIBUTING.md
- https://raw.githubusercontent.com/open-telemetry/opentelemetry-java-instrumentation/main/CONTRIBUTING.md
- https://raw.githubusercontent.com/open-telemetry/opentelemetry-collector-contrib/main/CONTRIBUTING.md
- https://raw.githubusercontent.com/aws/aws-cdk/main/CONTRIBUTING.md
- https://raw.githubusercontent.com/aws-powertools/powertools-lambda-python/develop/CONTRIBUTING.md
- `https://raw.githubusercontent.com/apache/airflow/main/CONTRIBUTING.md` → 404 on 22 Dec 2026.

**Issue searches run** (`is:issue is:open`, label shown, `sort=updated`, per_page=10; `total_count` printed per query): moto `good first issue` → 0, `need-help` → 0, recent open (sort=created) → 43 total; OpenSearch-Dashboards `good first issue` → 82, plus `created:>=2025-12-22` → 0; otel-collector-contrib `good first issue` → 11; otel-java-instrumentation `good first issue` → 0, `contribution welcome` → 10; dd-trace-py `good first issue` → 0; powertools `good first issue` → 2, `help wanted` → 4; kedacore/keda `good first issue` → 9; argo-cd `good first issue` → 36; signoz `good first issue` → 7; trivy `good first issue` → 7; pytest `good first issue` → 1; superset `good first issue` → 2; airflow `good first issue` → 94; helm `good first issue` → 8; kyverno `good first issue` → 11; minikube `good first issue` → 13; argo-workflows `good first issue` → 15; azure-pipelines-tasks `good first issue` → 0; opa `good first issue` → 0; dapr `good first issue` → 58; fastapi `good first issue` → 0; pydantic `good first issue` → 0; datadog-agent `good first issue` → 0; kibana `good first issue` → 96; aws-cdk `good first issue` → 42; sentry `good first issue` → 3. Label lists fetched for moto, dd-trace-py, otel-java-instrumentation and powertools via `/repos/.../labels?per_page=100`.

---

## Unverified / limitations (read before acting)

- **Issue state** is from GitHub's search API at ~16:40–17:00 UTC on 22 Dec 2026, not from opening each issue page; assignees can change at any moment. Re-check before commenting.
- **CLA/DCO** requirements were **not confirmed** for any Top-5 repo from the fetched docs; CNCF projects (Argo, Kyverno, OpenTelemetry) commonly use a CLA, but do not rely on this — check the PR template/`CONTRIBUTING` on your first PR.
- **Toolchain versions** verified only where stated: otel-java requires **Java 25**; aws-cdk needs Node ≥20 + Yarn 1 and "about 20 min" full build (from its CONTRIBUTING); moto uses `make init/test/lint/format`. Go versions, Argo/Kyverno/Airflow build times, Airflow Breeze specifics: **n/v**.
- **Effort S/M/L** is my inference from title/labels (no maintainer estimate; only aws-cdk has `effort/*` labels). "M" usually means 1–2 weekends for a first-time contributor in that repo.
- **Stars, last commit, latest release** are point-in-time snapshots (22 Dec 2026); commit date comes from the default-branch atom feed and may trail pushes by minutes. LocalStack's last commit is 23 Mar 2026 because the repo is archived.
- **Starter labels for the 10 "health-only" repos** were not checked — absence from the B/C notes is not evidence of no starter issues.
- The one-comment state of argo-workflows #18170 means someone may already be working on it; check the thread before claiming.
