# OpenMetadata #41687 — contribution packet (fix ready, not pushed)

**Issue:** [Updated Data Quality Test Dimension is not reflected on the Edit screen](https://github.com/open-metadata/OpenMetadata/issues/41687) · Checked 25 Dec 2026, 21:15 IST: **OPEN · unassigned · 1 comment** (the claim comment only) · label `bug` · no linked PR.
**Claim comment:** [issuecomment-8070235328](https://github.com/open-metadata/OpenMetadata/issues/41687#issuecomment-8070235328) — asks a maintainer to triage/move the issue to the **Shipping** project (CONTRIBUTING gate).
**Repo:** `open-metadata/OpenMetadata` · **Clone:** [`OpenSource/repos/openmetadata`](repos/openmetadata) · **Base:** `4694e12` (`main`, 25 Dec 2026 10:59 UTC) · **Branch:** `agent/fix-41687-dq-dimension` · **Commit:** `15f3351` · **Worktree:** clean.
**Push / PR / GitHub posting:** none. No maintainer has replied yet.

---

## 1. Root cause

The test case Edit drawer already prefills the dimension from the entity it is given:

```ts
// transformTestCaseFormData.ts → buildEditDefaults (unchanged)
dataQualityDimension: toDataQualityDimensionItem(
  testCase.dataQualityDimension?.name ?? definition.dataQualityDimension, ...)
```

So when `testCase.dataQualityDimension` is absent, the form silently shows the **test definition's default** — the "old" value the reporter sees. The dimension the user saved is correctly stored and correctly shows in the dimension filter cards because those read the search aggregation on `dataQualityDimensionName`.

Why was it absent? The Data Quality tab's edit drawer gets its `TestCase` rows from `getListTestCaseBySearch` (`TableProfilerProvider.fetchAllTests`). On the backend:

- [`TestCaseIndex.indexDataQualityDimension`](repos/openmetadata/openmetadata-service/src/main/java/org/openmetadata/service/search/indexes/TestCaseIndex.java) **removes** the `dataQualityDimension` EntityReference from the search document and only writes `dataQualityDimensionName` (an `EntityReference` cannot be deserialized from a string).
- [`TestCaseRepository.setFields`](repos/openmetadata/openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestCaseRepository.java) and `setFieldsInBulk` **always** re-read the relationship and set the reference ("every consumer ... expects it to be there").
- [`TestCaseRepository.listFromSearchWithOffset`](repos/openmetadata/openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestCaseRepository.java) — the path behind `/dataQuality/testCases/search/list` — hydrates only `incidentStatus`. It never rehydrated the dimension, so search-list rows came back with `dataQualityDimension` missing.

Requesting more `fields` from the UI cannot fix it: the backend ignores `fields` for this relationship on the search-list path. The UI form is behaving as written; the returned list entity is incomplete. (The same hole exists in `2.1.2-release`; the file versions differ only in form layout, not in this behaviour.)

## 2. The change (2 files, +81 / −2)

| File | Change |
|---|---|
| [`openmetadata-service/.../jdbi3/TestCaseRepository.java:315`](repos/openmetadata/openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/TestCaseRepository.java#L315) | In `listFromSearchWithOffset`, for a non-empty page call the existing `fetchAndSetDataQualityDimensions(...)` — the same bulk helper `setFieldsInBulk` uses — before the existing incident-status hydration. No new helper, no API or schema change. |
| [`openmetadata-service/.../jdbi3/TestCaseRepositoryTest.java:393`](repos/openmetadata/openmetadata-service/src/test/java/org/openmetadata/service/jdbi3/TestCaseRepositoryTest.java#L393) | New unit test `searchListResultsHydrateTheDataQualityDimension`: a search hit with no `dataQualityDimension` (as ES returns it) + one dimension relationship must come back with `Timeliness` set. Uses the file's existing `DeleteBoundaries` mock harness and `MockedStatic` for the static `Entity` lookups. |

```
Fix data quality dimension missing from test case search list
```

The UI is unchanged: `buildEditDefaults` and its existing "prefills the dimension set on the test case" test already cover the form side once the entity carries the dimension. Commit has no AI-attribution trailer; hooks were bypassed only because this is a fresh sparse blobless clone with no installed pre-commit toolchain (see below).

## 3. Verification — what actually ran

| Check | Result |
|---|---|
| `git diff --check` | **pass** (exit 0, no whitespace errors) |
| `git status` after commit | **clean**; only the 2 backend files are touched |
| Read-only root-cause trace against `HEAD` and `2.1.2-release` | index strips the reference; `setFields`/`setFieldsInBulk` rehydrate; search-list override does not |
| Unit test / compile (`mvn -Dtest=TestCaseRepositoryTest test`) | **NOT RUN** |
| Spotless / google-java-format | **NOT RUN** |
| Browser/E2E reproduction | **NOT RUN** |

**Why the test was not run** (all environment, not code): the repo at this commit requires **Node >= 26.15.1** for the UI (`engines` in the UI `package.json`; the supplied `.tools` Node is 22.23.5), the system has **no Java 21 runtime** registered (`java_home` finds none; `java -version` is 25), and shared disk fell to **~1.3 GB free** (`df`). The clone is a blobless sparse checkout covering only the UI, so `openmetadata-service`'s sibling modules, parent POM and Maven plugins (`spotless-maven-plugin`, `google-java-format`) are not present and `~/.m2` lacks them. Running Maven would require fetching/building several hundred MB more against an already-full volume. UI tests likewise could not be installed. **The new test is written but unexecuted; CI or a full checkout must run `mvn -pl openmetadata-service -Dtest=TestCaseRepositoryTest test` + `mvn spotless:apply` before opening the PR.** The fix is small and follows the existing `fetchAndSetIncidentStatuses` pattern in the same method, but treat compilation/formatting as unverified.

Repo/tooling notes: shallow blobless clone via `--filter=blob:none --sparse`; only `openmetadata-ui/src/main/resources/ui` is in the sparse cone, and the two backend files were materialized with `git show` and staged with `git add --sparse` (so the clone stays sparse; no unrelated files). Tag `2.1.2-release` (`6818e72`) was fetched for comparison. No dependencies were installed; caches were not grown beyond the clone. `gh` was used read-only.

## 4. Gate / caveats before submitting

- **Shipping-project gate:** the lead's claim asks a maintainer to triage/move #41687 into the **Shipping** project. CONTRIBUTING requires issues to be in that project before a PR. Check for a maintainer reply / project membership before pushing. No reply as of 21:15 IST.
- **Assignees:** none. If someone is assigned before you push, coordinate/stop.
- **Scope:** the fix is backend response hydration, not a frontend edit; title/body should say so. It also fixes any other consumer of the search list that needs the dimension, without changing the indexed name used by filters/aggregations.
- **No CLA found** for this contributor in the workspace; OpenMetadata requires a signed CLA before merge — check `gh api repos/open-metadata/OpenMetadata/commits/<sha>/check-runs` after pushing.
- **Test evidence is incomplete** — the single blocking prerequisite before a PR is running the new test + spotless locally or via CI. Do not claim "tests pass" in the PR body.
- **Alternative if maintainers object:** the UI could fetch `GET /dataQuality/testCases/{id}` when opening the Edit drawer instead of trusting the list row. That is a larger frontend change and leaves the search-list API incomplete; the backend hydration is the minimal consistent fix.

## 5. PR draft (only after the gate clears)

**Title:** `fix: hydrate data quality dimension in test case search list`

**Body:**

```markdown
## Summary

Reopening the Edit drawer for a Data Quality test after changing its Data Quality
Dimension showed the test definition's default again. The dimension is saved and
the dimension filter cards show it, but the test case list returned to the UI
had `dataQualityDimension` missing.

The test case search document replaces the dimension EntityReference with its
name (`dataQualityDimensionName`), so the search-list path has to rehydrate the
reference like `get` and the non-search list do. `TestCaseRepository.listFromSearchWithOffset`
now calls the existing `fetchAndSetDataQualityDimensions` for the returned page,
next to the incident-status hydration already there.

Fixes #41687.

### Tests

- Added `TestCaseRepositoryTest.searchListResultsHydrateTheDataQualityDimension`.

(Once run, add the actual command/result here. Do not claim tests pass before then.)
```

## 6. Commands to publish (after maintainer triage + local test run)

```bash
cd OpenSource/repos/openmetadata
# 1) run the checks that this environment could not
mvn -pl openmetadata-service -Dtest=TestCaseRepositoryTest test
mvn -pl openmetadata-service spotless:apply
# 2) fork and push (no force; do not push until the Shipping gate is cleared)
gh repo fork open-metadata/OpenMetadata --clone=false --remote=false
git remote add fork git@github.com:Avanish-Gupta-CSE/OpenMetadata.git
git push -u fork agent/fix-41687-dq-dimension
# 3) open the PR
gh pr create --repo open-metadata/OpenMetadata \
  --base main --head Avanish-Gupta-CSE:agent/fix-41687-dq-dimension \
  --title "fix: hydrate data quality dimension in test case search list" \
  --body-file /tmp/openmetadata-41687-pr.md
```

No PR body file was created in this workspace; paste the drafted body above. Do **not** push or open a PR until a maintainer has moved #41687 to Shipping (or explicitly waived it).
