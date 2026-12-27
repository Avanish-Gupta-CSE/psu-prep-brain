# OSS Skill Log

Append-only. One row per **merged** PR (or a substantive review/issue contribution worth remembering). No inflated claims — if it is not merged, it is not a resume line.

**How to add:** when a card moves to `done`, copy its `skill_tags` + `evidence`, add one row here, and update the matching stack-lane review. Roll up on the last Sunday of each month (20 min).

| Date | Card / PR | Repo | PR | Learned | What was hard | Tags |
|---|---|---|---|---|---|---|
| 2026-01-27 | [#18765](https://github.com/checkstyle/checkstyle/pull/18765) | checkstyle/checkstyle | #18765 | Javadoc AST token types; checkstyle regression-test conventions | Matching the new AST format in tests | java, static-analysis, test |
| 2026-01-28 | [#18780](https://github.com/checkstyle/checkstyle/pull/18780) | checkstyle/checkstyle | #18780 | Checkstyle violation-message mechanism; XPath assertions | NestedTryDepthCheck message wiring | java, static-analysis, test |
| 2026-03-15 | [#19231](https://github.com/checkstyle/checkstyle/pull/19231) | checkstyle/checkstyle | #19231 | XPath regression test patterns | Writing a meaningful regression case | java, static-analysis, test |
| 2026-03-16 | [#14752](https://github.com/laurent22/joplin/pull/14752) | laurent22/joplin | #14752 | Joplin i18n flow (`_()` wrapping) | Desktop UI strings + translation conventions | ts, react, i18n |
| 2026-12-22 | **baseline backfill** | — | — | Audit: 50 PRs authored · 28 merged · 4 external merges · 6 open external PRs | 9-month gap since last merge — revive queue first | — |

*Baseline rows were backfilled from public GitHub data on 22 Dec 2026 (see [OPEN-PRS.md](OPEN-PRS.md)). Add new rows below; don't edit old ones.*

---

## Stack-lane review (monthly, 20 min)

| Lane | Evidence that counts | Last merged | Next small bet |
|---|---|---|---|
| Java / Spring Boot | bug fix, validation, JPA/SQL test, Spring module PR | checkstyle #19231 (Mar 2026) | Spring Modulith #1048 (clean) — see shortlist §2.1 |
| TypeScript / React / Node | typed bug fix, component test, CLI/API change | joplin #14752 (Mar 2026) | Rocket.Chat revive PRs (in flight); Backstage watch |
| Python | library fix, pytest coverage, API/bot PR | — | Moto #10710 (clean) — see shortlist §2.1 |
| Observability (ELK · Datadog · OTel) | instrumentation/collector config + tests | — | Micrometer watch (top help-wanted claimed); OTel stretch |
| Kubernetes / Docker | manifest/Helm/controller fix, docs + CI | — | Argo #13610 multi-slice (join); watch |
| Cloud / AWS / Azure Pipelines | provider/CDK/CLI fix, pipeline template | — | Moto #10710 / AWS CDK (watch) |
| DB / SQL / CQRS | query/migration correctness, event-sourcing test | — | Spring Modulith #1048 (clean) · Fineract (Jira) |

**Rule of thumb:** a lane with no merged row in 2 months is fine — pick one small `learning` or `test` card next sprint. Only merged work goes on the resume/LinkedIn; phrase it truthfully ("contributed a fix to …"), never as employer work, never with inflated metrics.
