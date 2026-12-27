# Terraform AWS Provider #52039 — contribution packet (code committed; not pushed)

**Issue:** [aws_redshift_cluster: Read never sets manage_master_password, so the first apply after import fails](https://github.com/hashicorp/terraform-provider-aws/issues/52039) · checked 25 Dec 2026, 21:17 IST: **OPEN** · unassigned · no maintainer response · label-free · 1 comment.
**Claim comment:** [issuecomment-8070235791](https://github.com/hashicorp/terraform-provider-aws/issues/52039#issuecomment-8070235791) (Avanish-Gupta-CSE, 25 Dec 2026 15:45 UTC). No PR exists.
**Repo:** `hashicorp/terraform-provider-aws` · **Clone:** [`../repos/terraform-provider-aws`](../repos/terraform-provider-aws) · **Base:** `1666bf4c` (`main`, "Merge pull request #52011…") · **Branch:** `agent/fix-52039-redshift-manage-master-password` · **Commit:** `b333b2344e4a5ca6a9947a29b96e4ab956ff4284` · **Worktree:** clean.
**Status:** code + test + Changie fragment committed locally. **No push, no fork, no PR, no comment.** Build/test could not complete because the shared disk ran out of space — attempted twice (21:17–21:27 IST, then re-verified 22:10–22:14 IST after workspace cleanup; see §3).

---

## 1. What the bug is

`aws_redshift_cluster`'s Read sets `master_password_secret_arn` from the API response but never sets `manage_master_password`, and the schema had no `Computed` flag on that field. After `terraform import` of a cluster with an AWS-managed admin password, the imported state therefore has no `manage_master_password` value.

The next plan sees `+ manage_master_password = true`; Update sends `ManageMasterPassword: true` (cluster.go update path), and Redshift answers `InvalidParameterCombination: No modifications were requested`. The adoption can never converge because every subsequent plan repeats the same diff. This is exactly the report in #52039.

## 2. The change (3 files, +23 / −4)

| File | Change |
|---|---|
| [`internal/service/redshift/cluster.go:243`](../repos/terraform-provider-aws/internal/service/redshift/cluster.go#L243) | `manage_master_password` is now `Optional: true, Computed: true`. Read derives it from the API, so marking it Computed lets a configuration that omits it keep the value detected from AWS instead of showing a spurious diff. Existing explicit `true`/`false` values keep working; `ConflictsWith` (master_password, master_password_wo) is unchanged. Matches `docs/data-handling-and-conversion.md`: server-derived values should be Optional+Computed. |
| [`internal/service/redshift/cluster.go:672`](../repos/terraform-provider-aws/internal/service/redshift/cluster.go#L672) | `d.Set("manage_master_password", aws.ToString(rsc.MasterPasswordSecretArn) != "")` next to the existing `master_password_secret_arn` assignments. Empty/nil ARN → false; present ARN → true. |
| [`internal/service/redshift/cluster_test.go:1143`](../repos/terraform-provider-aws/internal/service/redshift/cluster_test.go#L1143) | `TestAccRedshiftCluster_manageMasterPassword`: removed `manage_master_password` from `ImportStateVerifyIgnore`; the import step now persists state (`ImportStatePersist: true`); added a follow-up step applying the same config with `PreApply` `plancheck.ExpectResourceAction(resourceName, plancheck.ResourceActionNoop)` and a check that `manage_master_password = true`. This is the import → re-plan/apply path from the issue. On the old code the plan is non-empty (`+ manage_master_password = true`) and the no-op check fails / apply hits the Redshift error; the fix makes the post-import plan a no-op. |
| [`.changes/6.x/unreleased/bug-20261225-212131.yaml`](../repos/terraform-provider-aws/.changes/6.x/unreleased/bug-20261225-212131.yaml) | Changie `bug` fragment generated with `changie new` (not by hand): Impact `resource/aws_redshift_cluster`, no PR number yet (CHANGELOG backfills it). |

No generated files, go.mod/go.sum, names data, or docs were touched. `website/docs/r/redshift_cluster.html.markdown` already documents the argument as Optional; `master_password_secret_kms_key_id` is also Optional+Computed in code and documented as Optional, so no docs change was made.

Commit message:

```
r/aws_redshift_cluster: Set manage_master_password in Read
```

## 3. Verification — what actually ran (and what did not)

| Check | Result |
|---|---|
| `gh issue view 52039 --repo hashicorp/terraform-provider-aws --comments` + JSON/timeline | OPEN, unassigned, only the claim comment (25 Dec 15:45 UTC), no linked PR, no maintainer reply. |
| `git clone --depth 1 https://github.com/hashicorp/terraform-provider-aws.git` | success, base `1666bf4c`; `go.mod` says `go 1.27.5`. The clone was deleted by workspace disk cleanup after the first attempt (patch saved at `OpenSource/patches/terraform-provider-aws.patch`, ~21:38 IST). Re-cloned 25 Dec 22:10 IST; base still `1666bf4c`. |
| `git switch -c agent/fix-52039-redshift-manage-master-password && git am ../../patches/terraform-provider-aws.patch` (22:10 IST) | patch applied cleanly as a new commit `6a8b5e30` (same tree/author/message; only committer timestamp differed). Re-ran `GIT_COMMITTER_DATE="2026-12-25T21:25:10+05:30" git commit --amend --no-edit --date="2026-12-25T21:25:10+05:30"` → **HEAD is exactly `b333b2344e4a5ca6a9947a29b96e4ab956ff4284` again**; author/committer dates both `2026-12-25 21:25:10 +0530`; diff vs `1666bf4c` is still 3 files, +23/−4. No content change was needed. |
| Go toolchain | `go1.27.5.darwin-arm64` downloaded from go.dev/dl and extracted to `OpenSource/repos/.tools/go`; `go version` → `go version go1.27.5 darwin/arm64`. Toolchain left in place; module + build caches were removed afterwards. |
| `gofmt -l internal/service/redshift/cluster.go internal/service/redshift/cluster_test.go` | no output (formatting clean). |
| `git diff --check` | pass. |
| `git status --short` after commit | clean. |
| `go test ./internal/service/redshift/ -run 'TestAccRedshiftCluster_manageMasterPassword' -count=1 -v` (attempt 1, 21:20 IST) | **NOT COMPLETE.** Module download reached 445 module zips (≈1.3 GB extracted) then shared disk was nearly exhausted (≈350 MB free); cancelled before compilation finished so as not to fill the disk. No test result. |
| `go build -buildvcs=false ./internal/service/redshift/` | **FAILED — no space left on device.** Exit 1. Errors were of the form `mkdir /var/folders/.../T/go-build.../b2040/: no space left on device` and `can't create $WORK/.../_pkg_.a: no space left on device`. Even this single service package pulls in most of the provider's dependency graph (`go list -deps` includes `internal/provider/...` and `terraform-plugin-testing/...`), so the Go build cache is large. |
| Retry `go build -buildvcs=false -p=1 ./internal/service/redshift/` after deleting the module download zips | **FAILED again — same `no space left on device` errors** (grew `GOCACHE` to ≈1.3 GB, then temp dir ran out). No successful compile. |
| Re-verification `go test ./internal/service/redshift/ -run '^TestAccRedshiftCluster_manageMasterPassword$' -count=1 -v` (attempt 2, 22:11–22:12 IST, with workspace `.tools/gopath` module cache kept by cleanup) | **FAILED TO BUILD — disk full again.** Downloaded 388 module zips; then `FAIL github.com/hashicorp/terraform-provider-aws/internal/service/redshift [build failed]` with `open /var/folders/.../T/go-build.../b2051/vet.cfg: no space left on device` and `can't create $WORK/.../_pkg_.a: open $WORK/.../_pkg_.a: no space left on device`. No test binary was produced, so the test did not run (not even a skip). |
| Re-verification retry `go test -vet=off ./internal/service/redshift/ -run '^TestAccRedshiftCluster_manageMasterPassword$' -count=1 -v` (22:13 IST, existing `GOCACHE` reused) | **FAILED TO BUILD — disk full again**, exit 1: `compile: writing output: write $WORK/.../_pkg_.a: no space left on device` (e.g. `aws-sdk-go-v2/service/ec2/schemas`, `ecs`, `eks`, `elasticache`). `GOCACHE` had grown to ≈1.6 GB with only ≈684 MB free. No test result. |
| `go vet` / `golangci-lint` / `make quick-fix` / semgrep | **Not run** — could not compile, and disk/time budget was exhausted. |
| Acceptance test execution | **Not run.** `TF_ACC` needs AWS credentials and creates a billable Redshift cluster (`ra3.large`); not safe/available in this workspace. |
| Module/build cache cleanup | First attempt: `.tools/gocache` and `.tools/gopath` deleted (module files read-only; removed with `chmod -R u+w`). Second attempt: `.tools/gocache` (≈1.6 GB) deleted again at 22:14 IST after the failure; `.tools/gopath` (≈1.1 GB module cache) and the clone (456 MB) kept for a retry. `.tools/go` (272 MB) kept. Disk free after cleanup: ≈2.3 GB (22:14 IST). |

**Bottom line:** the change is small, follows existing schema/Read patterns, and the test change is designed to fail on old code and pass on new code, but **it has not been compiled or run** — two separate sessions (four build/test invocations) all stopped on `no space left on device` in Go's temp dir / GOCACHE. Treat compile/test status as unverified until someone with ≥3 GB of genuinely free disk (and no competing writers) runs:

```bash
cd OpenSource/repos/terraform-provider-aws
export PATH="$PWD/../.tools/go/bin:$PATH" GOPATH="$PWD/../.tools/gopath" GOMODCACHE="$PWD/../.tools/gopath/pkg/mod" GOCACHE="$PWD/../.tools/gocache" GOTOOLCHAIN=local
go build -buildvcs=false ./internal/service/redshift/
go test ./internal/service/redshift/ -run 'TestAccRedshiftCluster_manageMasterPassword' -count=1 -v   # compiles; skips without TF_ACC
# With AWS creds + approval:
TF_ACC=1 go test ./internal/service/redshift/ -run '^TestAccRedshiftCluster_manageMasterPassword$' -count=1 -v -timeout 120m
```

**Note on the build failure:** all failures were environmental (`no space left on device` writing Go's temp work dir / cache), with no Go compiler/type error in the changed files reported before the disk filled. That distinction is not a substitute for a successful build; the test step is what proves the assertion actually passes. After the 22:14 cleanup the workspace had ≈2.3 GB free; the full provider test build needs roughly ≥3 GB of cache/temp headroom (it reached a 2.4 GB `GOCACHE` in the earlier attempt without finishing).

## 4. Caveats to check before submitting

- **Schema choice:** marking `manage_master_password` `Optional+Computed` is beyond the literal "set it in Read" suggestion, but is the provider's documented convention for API-derived values and avoids a diff for configs that omit the attribute. If a maintainer prefers a 1-line Read-only fix, dropping `Computed: true` is the only other code change.
- **Residual test risk:** the post-import `PreApply` no-op check depends on the plugin-testing framework including a no-op resource change. The pattern is used elsewhere in the repo (e.g. generated tag tests), but this specific test was not executed.
- **Import step:** `ImportStatePersist: true` with `ImportStateVerify: true` persists the imported state so the next step plans against it; `manage_master_password` was removed from `ImportStateVerifyIgnore`. If the next plan legitimately contains other unrelated drift, the test would fail for that reason.
- **Billing/time:** the acceptance test creates a Redshift cluster (and its managed Secrets Manager secret); CI will run it with maintainers' credentials.
- **AI usage policy:** `docs/ai-usage.md` requires disclosure in the PR and `🤖🤖🤖` in the title (the draft below does this). It also says the PR description must be human-crafted; **edit/shorten the draft into your own words** before opening, and be able to explain the change yourself.
- **No PR number yet:** the Changie fragment has no `PullRequest:` field; `changie`/CI backfills it after the PR exists. No `CHANGELOG.md` edit made.

## 5. Next steps (lead / human)

Fork and push commands (not run):

```bash
# one-time fork (creates Avanish-Gupta-CSE/terraform-provider-aws)
gh repo fork hashicorp/terraform-provider-aws --clone=false --remote=false

cd OpenSource/repos/terraform-provider-aws
git remote add fork https://github.com/Avanish-Gupta-CSE/terraform-provider-aws.git   # if not already present
git push -u fork agent/fix-52039-redshift-manage-master-password

gh pr create --repo hashicorp/terraform-provider-aws \
  --base main --head Avanish-Gupta-CSE:agent/fix-52039-redshift-manage-master-password \
  --title "r/aws_redshift_cluster: Set manage_master_password in Read 🤖🤖🤖" \
  --body-file /tmp/tfaws-52039-pr-body.md
```

**PR title (draft):** `r/aws_redshift_cluster: Set manage_master_password in Read 🤖🤖🤖`

**PR body (draft, matches `.github/PULL_REQUEST_TEMPLATE.md`; rewrite in your own words):**

```markdown
## Rollback Plan

If a change needs to be reverted, we will publish an updated version of the library.

## Changes to Security Controls

No changes to security controls. This only records an existing AWS-reported password-management setting in state.

### Description

After importing an `aws_redshift_cluster` whose admin password is managed by AWS Secrets Manager, the first plan offers `+ manage_master_password = true` and the following apply fails with `InvalidParameterCombination: No modifications were requested`, so the import never converges.

Read now sets `manage_master_password` from whether the API returns `MasterPasswordSecretArn`, and the attribute is `Optional+Computed` so configurations that leave it unset keep the detected value instead of showing a diff. The existing `manageMasterPassword` acceptance test no longer ignores the attribute on import and checks that a plan after import is a no-op.

AI assistance: I used an AI coding assistant to investigate the issue and draft the code, changelog fragment, and test change. I reviewed the diff and own the submission. (TODO: verify build/local tests before submitting.)

Closes #52039

### References

- #52039
- `internal/service/redshift/cluster.go` (`resourceCluster` schema and `resourceClusterRead`)
- `docs/data-handling-and-conversion.md` — Optional+Computed for server-derived values

### Output from Acceptance Testing

Not yet run locally (requires AWS credentials; the test creates a Redshift cluster). CI should run:

```console
% make testacc PKG=redshift TESTS='TestAccRedshiftCluster_manageMasterPassword' ACCTEST_PARALLELISM=1
```
```

## 6. Linear summary (for the board)

- **Done locally:** claimed task; verified issue still open/unassigned; shallow clone; Go 1.27.5 installed under `OpenSource/repos/.tools/go`; implemented Read fix + Computed; updated import/no-op regression test; generated Changie fragment; `gofmt`/`git diff --check` clean; commit `b333b2344e4a5ca6a9947a29b96e4ab956ff4284` on `agent/fix-52039-redshift-manage-master-password`; caches cleaned.
- **Blocked:** compile/test verification — `go test` cancelled and two `go build` attempts failed only because shared disk hit zero (`no space left on device` in Go temp dir). Re-verification after cleanup (22:10–22:14 IST, clone re-created + patch applied → HEAD still `b333b234`) failed the same way: `go test` exit 1 with `no space left on device` writing `vet.cfg` / `_pkg_.a`, and a `-vet=off` retry with `compile: writing output: write $WORK/.../_pkg_.a: no space left on device`. No test ran. `GOCACHE` deleted again; clone + module cache kept; ≈2.3 GB free. Acceptance test not run (billing/credentials).
- **Not done:** fork, push, PR, PR body posting, issue comment; leave to lead.
