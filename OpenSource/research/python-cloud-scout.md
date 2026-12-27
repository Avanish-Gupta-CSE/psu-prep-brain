# Python / AWS / cloud / K8s scout — 25 Dec 2026

**Task:** task-10 · **Scout:** scout-python-cloud · **Snapshot:** 25 Dec 2026, ~21:10–21:40 IST. **Read-only:** no comments, claims, pushes or clones.
**Question:** which *additional* Python / AWS / cloud / observability / K8s projects have **genuinely claimable** issues today?

---

## Verdict first

**The fresh-issue lane is saturated.** About **150 candidate issue numbers** (fresh unassigned, mostly 0-comment) went through a PR-mention search. Almost every fresh 0-comment issue in Moto, AWS Lambda Powertools, Prefect, Dagster, Superset, Great Expectations, OpenCost, KEDA, Argo CD, Crossplane and Trino **already had an open PR naming it — usually filed the same day — or the reporter wrote "I have a fix ready"**. The "free" filter is not the bottleneck; supply of genuinely free issues is.

Only **three projects** survived the strict check with real, current, claimable work:

| # | Project | Stack | Truly free issue(s) | Effort | Verdict |
|---|---|---|---|---|---|
| 1 | **[Apache Airflow](https://github.com/apache/airflow)** | Python · K8s executor · providers | **[#21900](https://github.com/apache/airflow/issues/21900)** | M–L | **Free but old (Mar 2022).** Maintainer invited a proposal/PR; 6 comments are workaround discussion, not a claim. Best *lane* fit; needs design agreement first. |
| 2 | **[Terraform AWS provider](https://github.com/hashicorp/terraform-provider-aws)** | Go · AWS · IaC | **[#52039](https://github.com/hashicorp/terraform-provider-aws/issues/52039)**, **[#52040](https://github.com/hashicorp/terraform-provider-aws/issues/52040)** (+ #52038, #52037, #52034, #52021, #52020, #52022) | S–M | **Best fresh supply.** Six-plus genuinely unclaimed issues created 23–25 Dec, 0 comments, no PR. AWS semantics + Go; big repo, untriaged, no maintainer ack yet. |
| 3 | **[Trino](https://github.com/trinodb/trino)** | Java · SQL engine · Iceberg/S3 | **[#32905](https://github.com/trinodb/trino/issues/32905)**, **[#32861](https://github.com/trinodb/trino/issues/32861)** | M–L | **Free, clean, but Java + design-heavy.** SQL/cloud-data adjacency, not Python/AWS SDK. Both need maintainer agreement on direction. |

**No clean fresh issue exists today in Moto, Powertools, Prefect, Dagster, Superset, Great Expectations, OpenCost, KEDA or Argo CD** — see the rejected list for the exact PR that kills each one. If the goal is "Python + AWS", the honest answer is: **Terraform AWS provider (AWS, Go) or Airflow #21900 (Python + K8s)**; Moto is dry until a new issue appears without a pre-written fix.

> Every state below is 25 Dec 2026. Issue supply moves in hours — re-run the same checks before commenting.

---

## Method (what "verified" means here)

1. **Discovery:** GraphQL `repository.issues(first:N, orderBy:CREATED_AT DESC, filterBy:{since:"2026-11-15", states:OPEN})` across 24 repos: Airflow, Superset, Dagster, Prefect, Great Expectations, dbt, Trino, Doris, OpenCost, Crossplane, Kyverno, Argo Workflows, OpenSearch Dashboards, SigNoz, PostHog, Grafana, Sentry, Vault, Terraform AWS provider, AWS CDK, Powertools Python, Argo CD, KEDA, Dapr. Also label search `is:open no:assignee comments:0 label:"good first issue"` per repo, and an older-window scan (Sep 2026 →) for Moto/Airflow.
2. **Comment/assignee check:** `gh issue view N --repo R --json state,assignees,labels,comments,body,createdAt` → must be OPEN, `assignees: []`, and comments must contain **no claim** ("I'd like to work on this", "working on it", "I have a fix ready") and no "PR #…" resolution.
3. **PR check:** GraphQL `search(query:"repo:R is:pr N", type:ISSUE, first:6)` (catches title/body/comment mentions, open **and** closed) plus issue timeline `CONNECTED_EVENT`/`CROSS_REFERENCED_EVENT` and `closedByPullRequestsReferences` for the finalists.
4. **Body scan:** for "I have a fix / ready / will open PR", "addressed by", `pull/` links.
5. **Gates:** licence + contributing text read where reachable (`CONTRIBUTING`, Airflow contributing docs). Gates I could not read are marked **n/v**.

**Author-claim rule applied strictly:** an issue whose *reporter* says "I have a fix ready and can open a PR once triaged" is treated as **claimed**, even with 0 comments — this alone eliminated most of the fresh Powertools and Moto queue.

---

## Top 3 — exact verification

### 1. Apache Airflow — Python + Kubernetes

**Repo:** [apache/airflow](https://github.com/apache/airflow) · Apache-2.0 · 48,071★ · pushed 25 Dec 2026.

| Issue | Created | Labels | Claim check (25 Dec 2026) | Effort | Why fit |
|---|---|---|---|---|---|
| **[#21900 — Enable kubernetes_pod_operator to reattach_on_restart when the worker dies](https://github.com/apache/airflow/issues/21900)** | 1 Mar 2022 | `area:providers`, `kind:feature`, `good first issue`, `provider:cncf-kubernetes` | **OPEN · unassigned · 6 comments (none a claim — workaround discussion by users) · 0 linked PR (timeline) · `is:pr 21900` → 0 hits · no claim comment · body has only repo/API file links** | M–L | Python + K8s orchestration; the exact bank-DevOps lane. Maintainer (potiuk) wrote: *"Do you have proposal to change the behaviour? Opening PR for that would be useful."* |

**Second Airflow candidate — do not start:** [#46293 — Allow passing `config_path` as a parameter to KubernetesExecutor](https://github.com/apache/airflow/issues/46293). Technically **OPEN · unassigned · 7 comments · no linked PR · no open PR mentions**; but a **closed PR #46784 ("46293: Adding a feature")** already exists, a contributor says they started looking, and the thread says `KubernetesExecutor` inside `executor_config` is **deprecated** and may raise `TypeError` after #10756; potiuk said wait for Airflow 3/Task SDK changes. **Deprecation-risk + stalled claim → watch only.**

**What to change (#21900):** `KubernetesPodOperator` already reattaches when the **scheduler** restarts (`reattach_on_restart`). When a **worker** gets SIGTERM, `TaskInstance` calls `on_kill`, and the operator deletes the pod (`kubernetes_pod.py` `on_kill`) — so the still-running pod is lost. The ask is to make worker-death also reattach instead of deleting the pod, without breaking real task cancellation. The reporter's own workaround (drop the `on_kill` call on SIGTERM, push an XCom, filter `is_eligible_to_retry`) is a starting point, not the accepted design. Expect to touch task-instance kill/retry semantics + the provider's `on_kill`, with unit tests.

**Setup/test hints:** Airflow's dev env is **Breeze** (Docker-based, heavy — full repo spin-up can take 20+ min and needs ≥ 8 GB free RAM). Provider tests live under `providers/cncf/kubernetes/tests/`. Exact Breeze command not verified in this pass (**n/v**) — read `contributing-docs/` before starting.

**Gates:** Apache-2.0. Contributing docs state **"No Assignments"** — do not ask to be assigned; comment *"working on it"* and open a PR (quote read 25 Dec 2026 from `contributing-docs/04_how_to_contribute.rst`: *"Please do not ask to be assigned; simply comment 'working on it'"*). **No CLA/DCO gate verified** for this issue (**n/v**). No issue-first approval blocker.

**Risks:** 3.7-year-old issue; behaviour change in retry/kill semantics needs a maintainer design nod before code; broad blast radius (task instance + K8s provider); two commenters offered only workarounds. **Comment with a 3–4 line design proposal first, wait for a maintainer, then build.**

---

### 2. Terraform AWS provider — Go + AWS (freshest supply)

**Repo:** [hashicorp/terraform-provider-aws](https://github.com/hashicorp/terraform-provider-aws) · MPL-2.0 · 11,185★ · pushed 24 Dec 2026.

All rows below: **OPEN · unassigned · 0 comments · 0 linked PR (timeline) · `is:pr N` → 0 · no claim text in body**. Labels are empty on the 25-Dec batch (untriaged).

| Issue | Created | Effort | What to change |
|---|---|---|---|
| **[#52039 — aws_redshift_cluster: Read never sets `manage_master_password`, so the first apply after import fails](https://github.com/hashicorp/terraform-provider-aws/issues/52039)** | 25 Dec 2026 | S–M | `internal/service/redshift/cluster.go`: `Read` sets `master_password_secret_arn` but never `manage_master_password`; after import the plan always shows `+ true`, update sends `ManageMasterPassword` and AWS answers `InvalidParameterCombination: No modifications were requested`. Proposal in issue: set it in Read from whether `MasterPasswordSecretArn` is present. Unit test + (optional) acceptance test. |
| **[#52040 — aws_ecs_cluster_capacity_providers: create returns before the cluster's attachments settle](https://github.com/hashicorp/terraform-provider-aws/issues/52040)** | 25 Dec 2026 | S–M | `internal/service/ecs/cluster.go` `waitClusterAvailable` only waits for cluster `status=ACTIVE`; a follow-up capacity-provider update fails with *"Cluster is processing a previous update"*. Wait for `attachmentsStatus` to reach `UPDATE_COMPLETE` (fail on `UPDATE_FAILED`) in create and update. |
| [#52038 — aws_db_instance: modify fails with InvalidDBInstanceState right after a parameter group change](https://github.com/hashicorp/terraform-provider-aws/issues/52038) | 25 Dec 2026 | S–M | Read/Update race after parameter-group change. | 
| [#52037 — aws_sagemaker_domain: retention_policy forces replacement although it is only sent to DeleteDomain](https://github.com/hashicorp/terraform-provider-aws/issues/52037) | 25 Dec 2026 | S | Diff-suppression / schema flag. |
| [#52034 — aws_cloudwatch_metric_alarm: actions_enabled ignored when evaluation_criteria (PromQL) is set](https://github.com/hashicorp/terraform-provider-aws/issues/52034) | 25 Dec 2026 | S–M | `ActionsEnabled` not sent on the PromQL path; also observability-adjacent. Author says they have not tested a fix. |
| **[#52021 — Allow shortening the hardcoded SQS queue-attribute propagation wait](https://github.com/hashicorp/terraform-provider-aws/issues/52021)** | 23 Dec 2026 | S–M | `internal/service/sqs/queue.go` `waitQueueAttributesPropagated` hardcodes 6 polls × 5 s; asks for an opt-out (env var / provider setting / per-resource). **Issue form answers "Would you like to implement the enhancement? No"** — no author claim. Needs a maintainer to pick among the 3 options first. |
| [#52020 — d/aws_route53_resolver_firewall_domain_list: look up managed lists by name + managed_list_type](https://github.com/hashicorp/terraform-provider-aws/issues/52020) | 23 Dec 2026 | M | Enhancement, `service/route53resolver`. |
| [#52022 — Technical debt: remove `chime` service package](https://github.com/hashicorp/terraform-provider-aws/issues/52022) | 23 Dec 2026 | M | `technical-debt`, `service/chime`. |

**Also clean per the same checks (23–25 Dec):** #52019 (new SageMaker resources — L), #52020, #52022, #52034, #52037, #52038. **No PR mentions found for any of them.**

**Setup/test hints:** Go toolchain + `make` in repo; service code under `internal/service/<svc>/`; unit test `go test ./internal/service/ecs/...` should work, acceptance tests need `TF_ACC=1` and real AWS credentials. Exact make targets not verified (**n/v**) — check the provider's `docs/contributing/` and Makefile. AWS credentials for acceptance runs cost money; prefer unit tests for a first PR.

**Gates:** MPL-2.0. **No root `CONTRIBUTING.md` file was returned by the contents API** (root has `docs/`, `mkdocs.yml`), so the formal contribution instructions live under `docs/` — read them before opening a PR. CLA/DCO requirement **n/v** (not verified in this pass). No bot/label blocker seen; issues are unlabelled.

**Risks:** untriaged and unacknowledged — comment first with the proposed diff location and ask if a PR is wanted; the repo is huge and CI is slow; one reporter filed 4 bugs in a day (possibly an agent queueing fixes), so a parallel PR could appear within hours; acceptance tests require AWS. Do **not** start #52030 (has PR #52032).

---

### 3. Trino — Java SQL engine (adjacent, not Python/AWS SDK)

**Repo:** [trinodb/trino](https://github.com/trinodb/trino) · Apache-2.0 · 13,628★ · pushed 25 Dec 2026.

| Issue | Created | Labels | Claim check (25 Dec 2026) | Effort | Why fit |
|---|---|---|---|---|---|
| **[#32905 — Iceberg REST catalog: opt-in conditional table loading (ETag) that works across queries](https://github.com/trinodb/trino/issues/32905)** | 20 Dec 2026 | none | **OPEN · unassigned · 0 comments · 0 linked PR · `is:pr 32905` → 0 · no claim text** | M–L | SQL engine over Iceberg on S3/cloud catalogs; caching/HTTP conditional requests. |
| **[#32861 — Relax overly strict mayFail / evaluation-order guards in planner and filter evaluation](https://github.com/trinodb/trino/issues/32861)** | 18 Dec 2026 | none | **OPEN · unassigned · 0 comments · 0 linked PR · `is:pr 32861` → 0 · no claim text** | M–L | SQL planner semantics; built on ISO SQL standard argument. Design-sensitive. |

**What to change (#32905):** Trino's `RESTTableCache` is keyed by `sessionId()`, which is **new for every query/catalog call**, so cached tables are never hit (cache was disabled in #30624). Every query re-downloads and parses full table metadata — worst for `information_schema.columns`. The issue asks to enable opt-in ETag/`If-None-Match` conditional loads that survive across queries (Iceberg's Java client `RESTTableCache` does this since 1.11, catalogs such as Lakekeeper/Polaris support it). Work: cache keying/lifecycle in the Iceberg REST connector, config flag, tests. **Not** a Python/AWS-SDK task; it is SQL/HTTP/Java.

**#32861:** planner/filter evaluation-order guards (`mayFail`) are stricter than ISO/IEC 9075-1 §6.3.3.3; needs careful semantic justification and likely a maintainer design discussion before code. High rejection risk if approached as a mechanical cleanup.

**Setup/test hints:** Maven multi-module build (JDK required); `./mvnw -pl plugin/trino-iceberg test -Dtest=...` style; exact JDK/version and test class **n/v**. Contributing file not fetched (404 on raw path) — read repo `CONTRIBUTING.md`/docs before PR; CLA/DCO **n/v**.

**Risks:** Java stack — lower fit than Python; both issues are design-heavy; Trino maintainers are strict on planner semantics; no labels/maintainer acknowledgement. Good "if you accept Java/SQL" option, not a quick win.

---

## Assessed table (12 projects)

Activity = observed issue/PR traffic on 25 Dec 2026; ★ only where pulled via GraphQL.

| Project | Stack | Activity (25 Dec) | Gates / licence | Free issue after strict check | Verdict |
|---|---|---|---|---|---|
| **Apache Airflow** | Python, K8s executor | very high · 48,071★ · pushed 25 Dec | Apache-2.0; "no assignments — comment working on it"; CLA n/v | **#21900** | ✅ Free, old; design-first. #46293 watch (deprecation). |
| **Terraform AWS provider** | Go, AWS, IaC | very high · 11,185★ · pushed 24 Dec | MPL-2.0; contributing under `docs/`; CLA/DCO n/v | **#52039, #52040**, #52038, #52037, #52034, #52021, #52020, #52022, #52019 | ✅ Best fresh supply. Untriaged. |
| **Trino** | Java, SQL, Iceberg | high · 13,628★ · pushed 25 Dec | Apache-2.0; CLA n/v | **#32905, #32861** | ✅ Free, Java, design-heavy. |
| **Moto** | Python, AWS APIs | very high (fix PRs same day) | Apache-2.0 | **none** | ❌ Saturated; every checked issue → open PR or author-claimed. |
| **AWS Lambda Powertools (Python)** | Python, AWS Lambda | very high | MIT-0 | **none** | ❌ Every clean-looking one: reporter says "fix ready". |
| **Prefect** | Python, orchestration, AWS S3 | very high | not checked | **none** | ❌ 6/6 checked issues map 1:1 to open PRs. |
| **Dagster** | Python, data orchestration, dagster-aws | very high | not checked | **none** | ❌ 4/4 checked issues → open PR same day. |
| **Apache Superset** | Python/TS, SQL, dashboards | very high | not checked | **none** | ❌ ~12 fresh issues each → open PR same day. |
| **Great Expectations** | Python, data quality | high | not checked | **none** | ❌ #12401→PR #12402; #12393→PRs #12405/#12394. |
| **OpenCost** | Go, K8s, cloud cost | very high | not checked | **none** | ❌ #4536→#4537, #4534→#4535; #4538/#4539 comments "WIP". |
| **KEDA** | Go, K8s autoscaling | high | not checked | **none** | ❌ #8524→#8526; #8528 & #8466 author says "Yes" to implementing; #8465 comment-claimed. |
| **Argo CD** | Go, K8s GitOps | very high | not checked | **none** | ❌ 9 fresh checked → PR or 2 claim comments (#31960). |

**Also scanned, no clean win in the timebox:** Apache Doris (4 checked → PRs), Crossplane (fresh ones → PRs; #8093 has no PR but is a security RFC/discussion, not a task), dbt (#v2 bugs mostly triaged, not claim-checked), Kyverno, Argo Workflows (multi-slice #13610 already known), OpenSearch Dashboards (20 strict-label issues, all 2023 and stale — prior research), SigNoz, PostHog, Grafana, Sentry, Vault, AWS CDK, Dapr.

---

## Top 3 details — setup, tests, risks (condensed)

### Airflow #21900
- **Area:** `providers/cncf/kubernetes`; `KubernetesPodOperator.on_kill` deletes pod; `TaskInstance` kill/retry path.
- **Proposal to write first:** preserve pod on worker SIGTERM when `reattach_on_restart` is set; distinguish worker kill from user cancel; make retry check "pod still exists" rather than consuming a user retry; add unit tests with mocked K8s client (and K8s integration test if feasible).
- **Test:** provider unit tests (pytest) under Breeze; K8s tests need a cluster/kind — n/v on exact marker.
- **Risks:** semantics change; prior feature request is 3.7 years old; heavy Breeze env; maintainers may prefer a different state model (the 2026 comment describes an XCom/retry-count workaround).

### Terraform AWS #52039 / #52040 / #52021
- **#52039:** `internal/service/redshift/cluster.go` — Read should set `manage_master_password` from `MasterPasswordSecretArn` presence; add unit test on Read + import-replan scenario.
- **#52040:** `internal/service/ecs/cluster.go` `waitClusterAvailable` → wait `attachmentsStatus` in create/update of `aws_ecs_cluster_capacity_providers`; add waiter state test.
- **#52021:** `internal/service/sqs/queue.go` `waitQueueAttributesPropagated` constants (6 × 5 s, `ContinuousTargetOccurence: 6`, `MinimumTimeout: 5s`) — design choice between env var, provider setting, or per-resource; maintainer must pick first.
- **Build/test:** Go; `go test ./internal/service/<svc>/...` (inferred); acceptance runs need real AWS (`TF_ACC=1`). Make targets n/v.
- **Risks:** big repo/CI, no triage labels yet, untriaged reporter batch may already imply fixes in flight, acceptance tests cost AWS. Comment first.

### Trino #32905 / #32861
- **#32905:** Iceberg REST connector `RESTTableCache` keyed by session id; add cross-query/opt-in cache with ETag (`If-None-Match` → 304), flag it; add tests for 304/no-body path and `information_schema.columns` N-load blow-up.
- **#32861:** planner/filter `mayFail` guards; requires SQL-standard argument; likely needs design agreement.
- **Build/test:** Maven (`./mvnw`), long module builds. Exact module/test command n/v.
- **Risks:** Java, strict planner review, both may be re-scoped.

---

## Rejected / watch list (25 Dec 2026)

### Moto — no clean issue (strongest lane, driest queue)
Every unassigned 0-comment candidate checked had an open PR naming it, or the reporter claimed it:
- **#10746** SSM Tier filter — author: *"I have a small fix with a regression test ready and can open a PR if this is accepted"* → **author-claimed** (0 comments, no PR).
- **#10745** CloudWatch `describe_alarms` filters — reporter has a fix (commenters stepped back).
- Taken: #10713→#10729; #10700→#10702; #10699→#10703; #10723→#10724; #10709→#10712; #10708→#10711; #10683→#10684; #10591→#10594; #10721→#10722; #10696→#10704/#10697; #10695→#10701; #10719→#10720; #10725→#10728; #10557→#10558; #10502→#10503/#10504/#10505; #10501→#10506; #10499→#10500; #10215→#10533/#10296; #10078→#10095; #10105→#10112; #10570→#10670/#10578; #10710→#10497 (excluded, known).
- **Watch:** re-run the scan on unlabelled *fresh* Moto bugs and move within minutes; set label notifications.

### AWS Lambda Powertools Python — author-claimed queue
- #9096 (SigV4 httpx multipart), #9085 (BatchGetSecretValue >10 names), #9083 (Kafka tombstones), #9086 (decorator partial handlers) — each body ends *"I have this ready … will open the PR once this is triaged"* → **author-claimed** (0 comments, no PR).
- #9046 claimed + PR #9058. Taken: #9068→#9070; #9067→#9069; #9088→#9091; #9093→#9094.
- Watch: MIT-0, friendly maintainers; fresh issues are grabbed same day.

### Prefect — all six checked map to open PRs
#24603→#24604, #24605→#24606, #24608→#24609, #24576→#24577, #24559→#24560, #24541→#24542.

### Dagster — same pattern
#34664 (dagster-aws Pipes CloudWatch polling — excellent fit on paper)→#34665; #34685→#34686; #34682→#34684; #34681→#34683.

### Apache Superset — every checked issue had a same-day PR
#48668→#48669/#48670; #48644→#48645; #48646→#48649/#48648; #48554→#48555; #48627→#48628; #48622→#48623; #48620→#48621; #48603→#48604; #48585→#48586; #48569→#48570; #48565→#48566; #48557→#48559/#48558; #48658→#48659; #48647→#48651; #48624/#48627 search hits mostly unrelated merged PRs — treat as not clean.

### Great Expectations
#12401→#12402; #12393→#12405/#12394.

### OpenCost
#4536→#4537; #4534→#4535; #4539/#4538 → comments "WIP" (claim); #4515→#4516; #4512→#4513; #4510→#4511; #4508→#4509; #4506→#4507; #4504→#4505; #4497→#4499; #4489→#4491; #4484→#4485; #4526→#4528; #4525→#4529; #4500→#4501; #4520 overlap with tracking issue #4231.

### KEDA
#8524→#8526; **#8528** GCP IAM for Memorystore Valkey — issue form "implementing yourself? **Yes**" → author-claimed; **#8466** disable ScaledJob controller — same "Yes" → author-claimed; #8465 comment claim ("could you please assign this to me?"); #8477→PR #8412.

### Argo CD
#31960 — two "I would like to work on this" comments → claimed; #31930→#31932; #31923→#31925; #31895→#31838; #31892→#31894; #31883→#31887; #31885→#31890; #31941/#31929 only old unrelated PR hits (treat as not clean).

### Crossplane
#8195→#8198; #8143→#8149/#8199/#8144; #8163→#8155; #8133→#8160; #8128→#8129; #8103→#8104; #8120→#8200/#8132; #8115→#8113/#8112/#8111 (closed). **#8093** "Required Resources Security" — 0 comments, no PR, but an RFC/security discussion, not a scoped code task.

### Apache Doris
#72524→#71895; #72477→#72478; #72466→#72580; #72499 old unrelated hits. Not pursued further (Java/C++ stack).

### Airflow #46293
OPEN · unassigned · no linked PR · no open PR mentions — **but** closed PR #46784 exists, a contributor started looking, maintainers said wait for Airflow 3/Task SDK, and `KubernetesExecutor` in `executor_config` is now deprecated → **watch, do not take**.

### Gates / licence notes (prior research, not re-verified today)
- **Grafana** — AGPL-3.0 + CLA → skip for a bank employee.
- **Vault** — BUSL-1.1 (source-available since 1.19) → skip; also Go.
- **OpenSearch Dashboards** — strict GFI list is stale (2023–24, 0 fresh), prior research.
- **SigNoz / PostHog** — Go backend / heavy frontend; not claimed-checked this pass.

---

## Best place to start (ranked)

1. **Terraform AWS provider #52039** — smallest crisp bug: one missing assignment in `Read` with a clear import-replan repro. Comment first ("I can send a PR for `manage_master_password` in Read + a unit test"), wait for a nod. Backup: **#52040** (waiter fix), **#52021** (needs maintainer to choose an option). Act fast — fresh batch may attract parallel PRs.
2. **Airflow #21900** — if you want the Python + K8s lane and can spend an hour on a design proposal first. Maintainer already invited a proposal/PR; the issue is old, so there is no rush-claim problem — but competing implementers are possible.
3. **Trino #32905** — only if Java/SQL is acceptable and you want an Iceberg/REST caching project; read the thread's design first.
4. **Do not** comment on author-claimed issues (Moto #10746, Powertools #9096/#9085/#9083/#9086, KEDA #8528/#8466) even though they show 0 comments — the reporter said they have the fix.
5. **Set watches now** (GitHub → repo → Watch → Issues + label where available) and re-run this strict scan in 2–3 days; fresh unlabelled Python/AWS issues are claimed within hours in every repo surveyed.

---

## Evidence limits
- Everything claim-related is a **25 Dec 2026 ~21:10–21:40 IST** snapshot; issue state/PRs can change in minutes.
- Star counts and `pushedAt` only for the three finalists (GraphQL); other repos' activity is qualitative from observed same-day issue/PR traffic.
- Setup commands (`go test …`, Breeze, Maven) are **inferred** unless explicitly marked; not run. No builds/clones were made.
- CLA/DCO status for Terraform AWS provider and Trino was **n/v** (contributing docs not fetched).
- "No open PR mentions N" = GraphQL search `repo:R is:pr N` returned 0 results for that repo's PRs (any state), plus timeline linked-PR check for finalists.
