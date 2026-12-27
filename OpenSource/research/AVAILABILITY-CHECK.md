# Availability check — "unassigned" is not "free"

> **Claim-check correction (25 Dec 2026, 21:05 IST):** the "free" issues **Moto #10710**, **Spring Modulith #1048**, and **Ghost #33737** are now covered by open PRs — **#10497**, **#1641**, **#33815** respectively (the PRs mention the issue numbers in title/body; GitHub's "linked PR" UI did not show them). Do **not** take them. The earlier "clean" references below are historical. New scouts are finding replacement issues now.



**Second-pass check by lead, 22 Dec 2026 (IST)** · Companion to [`PROJECT-SHORTLIST.md`](../PROJECT-SHORTLIST.md) §2 and `research/{jvm-banking,js-node,python-cloud}.md`.
**Why this file:** the first research pass counted open issues labelled `good first issue` / `help wanted` and checked `assignees: []`. That is **not enough**. Most attractive starter issues are already claimed through **linked PRs** or **"I'd like to work on this" comments** while the assignee field stays empty. This file records the stricter check.

## Method (what was checked)

1. **Search API, strict filter:** `repo:<repo> is:issue is:open no:assignee -linked:pr` plus the repo's starter label (`good first issue`, `help wanted`, `contribution welcome`, `up-for-grabs`, `approved`); sorted by updated and/or created.
2. **Issue pages (HTML embedded data):** `state`, `assignedActors`, `linkedPullRequests` (open/closed + numbers), `totalCommentsCount`, `updatedAt`.
3. **Thread read:** the actual comments (`conversation.entries[].comment`) for claim-like messages ("I'd like to work on this", "I am on it", "assign me", "I have a PR", etc.).
4. Search counts are a snapshot; a "0 unclaimed" result can still contain issues with a comment claim from the same day. **Always re-check the thread before commenting.**

## What is genuinely free right now (verified 22 Dec 2026)

| Project | Issue | Verification | Effort guess | First step |
|---|---|---|---|---|
| **Moto** (Python/AWS) | [#10710 — SQS: FIFO deduplication forgets deleted messages and ignores DeduplicationScope](https://github.com/getmoto/moto/issues/10710) | OPEN · unassigned · **0 comments** · no linked PR · created 11 Dec 2026 · unlabeled | S–M | Comment first to confirm a maintainer wants a PR; add failing pytest; fix; run `make test`/targeted tests. |
| **Spring Modulith** (Java/Spring) | [#1048 — Maven-site integration for generated docs](https://github.com/spring-projects/spring-modulith/issues/1048) | OPEN · unassigned · 2 comments · no linked PR; maintainer: “I'd happily accept a contribution” (Feb 2025) | S–M | Comment your plan; build docs integration; run docs build. |
| **Apache Airflow** (Python/K8s) | [#21900 — reattach_on_restart when the worker dies](https://github.com/apache/airflow/issues/21900) · [#46293 — `config_path` as a KubernetesExecutor parameter](https://github.com/apache/airflow/issues/46293) | OPEN · unassigned · no linked PR · no clear claim in thread; maintainer asks for a proposal/PR. #46293 was unassigned under Airflow's new assignment policy | M | Read the thread; write a design proposal; comment. Breeze dev env is heavy. |
| **Argo Workflows** (Go/K8s) | [#13610 — refactor test files to remove YAML-holding variables](https://github.com/argoproj/argo-workflows/issues/13610) | OPEN · unassigned · no linked PR · **multi-slice issue**; maintainers are actively merging one-file PRs; 34 comments and many slices already taken | S per slice | Read the checklist / latest comments; claim one **unclaimed** file; follow one-file-per-PR rule. |
| **Checkstyle** (Java warm lane) | No clean GFI right now — see below | 191 open `approved` unclaimed/no-linked-PR issues exist, but the fresh ones checked (#23573, #23532, #23529, #23334, #21417) are already claimed in comments. Scan `approved` further and read comments before claiming. | S–M | Or do a review / docs PR; your 3 merged PRs are context here. |

**No other issue we checked is clean today.** The honest answer: if you want to start *today* on a brand-new repo, **Moto #10710** is the cleanest verified lead; **Spring Modulith #1048** is the cleanest Java/Spring lead; **Argo #13610** is the best "join a multi-slice effort" option; **Airflow #21900/#46293** need a proposal. Otherwise, **revive your 6 open PRs first** (see `OPEN-PRS.md`).

## What looked free, but is already claimed

### Testcontainers Java — 7 GFI, effectively 0 clean
| Issue | Linked open PRs | Comments signal | Verdict |
|---|---|---|---|
| [#8797](https://github.com/testcontainers/testcontainers-java/issues/8797) getR2dbcUrl | **5** (11252, 11364, 11571, 11842, 11969) | 15 comments | **Don't take** — multiple implementations already open |
| [#1537](https://github.com/testcontainers/testcontainers-java/issues/1537) Hikari properties | **2** (11773, 11947) | 13 comments | Don't take |
| [#3066](https://github.com/testcontainers/testcontainers-java/issues/3066) MongoDB init scripts | **4** (11331, 11954, 11965, 12064) | 18 comments | Don't take |
| [#1167](https://github.com/testcontainers/testcontainers-java/issues/1167) docs/examples | 0 | several “I'd like to work on this” (last Sep 2026) | Claimed in comments — ask before doing anything |
| Strict scan: 1 unclaimed GFI (#1167); 11 unclaimed `help wanted` | — | #1495 & #2516 also have comment claimants; rest are 2020–2023 | **Watch** — don't make this your first new-repo bet based on the old count |

### JS/TS/React/Node
| Project | Raw GFI | Strict unclaimed | What we found |
|---|---|---|---|
| **Backstage** | 32 | **2** — #13402 (Asciidoc TechDocs; 74 comments), #31749 (adoption stories; open to anyone) | #35281 has **linked PR #37804**; #29655 has linked PR; #30740 has linked PR; #20955 is a ContribFest checklist (several people claiming pieces, PRs ± linked) → no clean code starter |
| **Rocket.Chat** | 7 | **0** | #26723 has **10 linked open PRs**; #909/#23977/#2839 claimed/old → warm lane only for your 4 open PRs |
| **ToolJet** | 9 GFI + 23 up-for-grabs | 0 GFI; 15 up-for-grabs | #18233 (Razorpay) & #18234 (Chargebee) claimed in comments; only #4672 has 0 comments (old S3 config storage feature). AGPL + wait-for-assignment |
| **Grafana** | 15 | **2** — #59705, #73984 | both claimed in comments; AGPL + CLA anyway |
| **Storybook** | 4 | **0** | — |
| **Micrometer** (help wanted) | 26 | **9** | Checked 8 of the 9: #1784 claimed *today*; #4982/#3150/#5469 have PRs mentioned; #6502 has PR #7146; #1252 claimed; #1700 claimed → none clean; the 9th (#575) is from 2018 |
| **Kyverno** | 11 | 1 (#19382) | 2 people already asked to take #19382 → effectively claimed |
| **OpenTelemetry Java** | 0 GFI, 10 `contribution welcome` | 4 | #14395 claimed by 2 commenters; #14628 has PR #19117; #10104 someone plans PR; #7030 has interest → watch |
| **Joplin / JSON Schema / Spring Boot / OpenRewrite / SkyWalking / ShardingSphere / Calcite** | — | 0 starter-ish | Warm only (Joplin/JSON Schema), or 0 open starter labels |

### Python / cloud / K8s
| Project | Raw starter count | Strict unclaimed | What we found |
|---|---|---|---|
| **OpenSearch** | 69 GFI | 8 | Checked 5 (#6323, #9675, #18239, #766, #12919): **all claimed in comments**; the rest are older → watch |
| **Airflow** | 94 GFI | 21 | #21599, #16793 claimed/assigned; #21900 and #46293 look open (see clean table) → **possible** |
| **Argo Workflows** | 15 GFI | 1 (#13610) | #18170, #14792, #15068 all have linked PRs; #13610 is a multi-slice refactor you can join |
| **Keycloak** | 6 GFI | 0 | all 3 unassigned GFI have linked PRs (#51110, #52402, 4× on #41640) |
| **AWS CDK** | 42 GFI | 4 | all 4 are old (2022–2024), comments not checked → low priority |
| **Moto** | 0 GFI | 11 open unassigned issues | #10710 is clean (fresh, 0 comments); others: #10190/#8451/#7363/#5906 claimed; #9073 has a PR batch; rest discussion/old → **#10710 is the one** |
| **Debezium/dbz** | 31 GFI | top 10 all assigned | watch only |
| **LocalStack** | — | — | **archived 23 Mar 2026 — read-only** |

## Claim protocol (add to Scout / your own triage)

1. Query: `repo:<o/r> is:issue is:open no:assignee -linked:pr label:"<starter label>" sort:created` → then **open each candidate**.
2. Reject if: linked PR (open **or** recently merged), "I'm on it"/"I'd like to work" comment without maintainer response, or post-claim silence is ambiguous.
2b. **Search PR titles/bodies for the issue number** (`gh pr list --repo R --state open --search N`; also `--state all`). An open PR can reference the issue only in text — Moto #10710→#10497, Ghost #33737→#33815, Spring Modulith #1048→#1641 — and linkedPullRequests stays empty. Reject if found.
3. Prefer: **created in last 14 days**, 0–1 comments, or a maintainer explicitly says "welcome / go ahead" or "unassigned".
4. If the only issue is old and claimed >2 weeks ago with no PR, one polite "is this still being worked on?" comment is allowed; if no reply, move on.
5. Don't take a second issue when you already have 2 WIP. Don't ask for assignment on 5 issues at once.

**Cleanest repeatable query** (works on any repo with GFI labels):
`repo:<owner>/<repo> is:issue is:open no:assignee -linked:pr comments:0 label:"good first issue" sort:created` → if 0, relax `comments:0` to `comments:<3` and READ the comments, or pick an unlabeled fresh bug you can reproduce.

*Recorded 22 Dec 2026. Re-check before acting.*
