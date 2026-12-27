# JSP / J2EE / Servlet / JSF / HTML — Open-Source Scout

> **Verified:** 25 Dec 2026, ~21:05–21:35 IST · **Scout:** scout-jsp-html · **Slice:** literal JSP / J2EE / Servlet / JSF / Thymeleaf / FreeMarker / HTML web projects (legacy-friendly), Java backend.
> **Ask:** genuinely claimable issues for Avanish (UCO Bank DIT Kolkata; Java, Spring Boot, JSP/J2EE, JSF-ish, HTML, React/TS, Oracle/MySQL, Docker, AWS).
> **Snapshot, not a promise.** Every issue below was open at the stated time. Re-run the strict check before commenting — the Dec 25 correction in [`AVAILABILITY-CHECK.md`](AVAILABILITY-CHECK.md) (Moto #10710 → PR #10497, Ghost #33737 → PR #33815, Spring Modulith #1048 → PR #1641) is exactly why "unassigned + 0 comments" is not enough. **No comments, claims, pushes or clones were made.**

## Method (what "free" means here)

1. **Repo health / tracker:** `gh api repos/R` → `has_issues`, `archived`, `pushed_at`, stars, licence. `has_issues=false` ⇒ not a GitHub-issue lane (Jira/Bugzilla/mailing list); stated explicitly per project.
2. **Stack from files, not from README claims:** GitHub git-tree listing (`git/trees/HEAD?recursive=1`) + counts of `.jsp/.jspx/.xhtml/.html/.ftl` and `pom.xml/build.gradle`; `build.gradle` dependency read directly for PetClinic (`spring-boot-starter-thymeleaf`). Counts are files in the default-branch tree at check time, not LOC.
3. **Claim check per candidate:**
   - `gh issue view N --json state,assignees,labels,comments,body,author` → open, no assignees, read **every** comment (reject "I'd like to work on this", "I'm on it", "will open a PR").
   - `gh api graphql` → `issue.timelineItems(itemTypes:[CROSS_REFERENCED_EVENT])` → prints **PullRequest** sources (number/state/title). This catches PRs that mention the issue only in title/body.
   - `gh pr list --repo R --state all --search "N"` → then filter hits for the actual issue number (search returns fuzzy/noisy matches such as Dependabot PRs; a hit is not a claim, and a real PR is a rejection).
   - Body scanned for "addressed by", "PR #", "I have a fix", "can turn into a PR".
4. **Gates:** raw `CONTRIBUTING.md`/`README.md` via `raw.githubusercontent.com`; repo contents for a CONTRIBUTING file. Missing file ⇒ marked n/v, not assumed.
5. **Limits:** shared GitHub search quota (30 req/min for the whole token) was exhausted once and reset mid-pass; state/label/comment/xref data came from GraphQL (separate bucket). No follow-up beyond the pages read. Effort S/M/L is my estimate, not a project label. "n/v" = not verified.

---

## Verdict first — 3 genuinely free issues (all Eclipse Jetty)

**Why Jetty:** the only J2EE/Servlet project in this slice whose GitHub issue queue has *fresh, unassigned, unclaimed, non-trivial* work right now. 218 open issues, 67 open PRs, HEAD commit 23 Dec 2026, 4,113★. It is a Servlet 6 / Jakarta EE 11 container (JSP served via Apache Jasper; 93 `.jsp` + 126 `.html` files in the repo tree). Full stack fit is "Java/J2EE/Servlet", not JSP tag authoring. Gate: **ECA must be signed before a contribution is accepted** — email must match the GitHub commit email ([CONTRIBUTING.md](https://github.com/jetty/jetty.project/blob/HEAD/CONTRIBUTING.md), read 25 Dec 2026).

### 1. Jetty [#16314](https://github.com/jetty/jetty.project/issues/16314) — *ServletApiRequest.getSession may throw on concurrent invalidation* — **best single pick**
- **Labels:** `Bug` · **Created:** 24 Dec 2026 21:47 UTC · **Author:** jeffrey-easyesi (community) · **Effort:** S–M (race + regression test; the issue includes a standalone reproducer servlet for 12.1.16/ee11).
- **Exact verification (25 Dec 2026, ~21:20 IST):** `gh issue view 16314 --repo jetty/jetty.project` → **OPEN**, `assignees: []`, **0 comments**; GraphQL `CROSS_REFERENCED_EVENT` → **no PR** referenced; `gh pr list --state all --search 16314` → only unrelated March-2026 Dependabot PRs (predate the issue; cannot reference it). No claim in the body.
- **Caveat:** no maintainer "go ahead" yet (issue is ~1 day old; Christmas period). Comment first with a repro/plan. This is the cleanest *literal Servlet/J2EE* free issue found.

### 2. Jetty [#16257](https://github.com/jetty/jetty.project/issues/16257) — *Review ContainerLifeCycle.addManaged()* — **best maintainer-authored spec**
- **Labels:** `Bug` · **Created:** 9 Dec 2026 09:10 UTC · **Author:** sbordet (Simone Bordet, Jetty committer/lead) · **Effort:** S–M.
- **What it asks:** if `doStart()` throws, `addManaged()` has already added the bean → leak or repeat-add on restart. Body spells out the fix contract: roll back via `removeBean()` only if `addBean()` actually added it; attach the rollback exception with `addSuppressed()`; add tests in `ContainerLifeCycleTest`; audit callers that retry. Clear `Done when`, no design ambiguity left.
- **Exact verification (25 Dec 2026, ~21:20 IST):** **OPEN**, `assignees: []`, **0 comments**, **no PR** in `CROSS_REFERENCED_EVENT`; the only search hit is **merged PR #16250** (7 Dec — *before* this issue existed, different topic: `JakartaWebSocketClientContainer` lazy init) → not a covering PR. `gh pr list --state all --search 16257` → only that one. No claim comment.
- **Caveat:** core class used everywhere — body itself flags a behavior-change audit. Expect a careful review; read the linked history first.

### 3. Jetty [#16298](https://github.com/jetty/jetty.project/issues/16298) — *Add opt-in content-hash (strong) ETag for static resources…* — **medium, committer-authored, HTTP/browser-facing**
- **Labels:** `Enhancement` · **Created:** 18 Dec 2026 19:10 UTC · **Author:** joakime (Joakim Erdfelt, Jetty committer) · **Effort:** M.
- **What it asks:** static-resource validation currently relies on metadata ETags, which can return a stale `304`; add an opt-in content-hash strong ETag so conditional requests stay correct when `Last-Modified`/length are unreliable. Touches `ResourceService` / `ResourceHandler` and is reachable via ee8–ee11 `ResourceServlet`.
- **Exact verification (25 Dec 2026, ~21:20 IST):** **OPEN**, `assignees: []`, **0 comments**, **no PR** xref; `gh pr list --state all --search 16298` → **zero hits**. No claim in body.
- **Caveat:** more design surface than #16314/#16257 (opt-in flag, core resource path, ee layers) — do #1 or #2 first.

### Also verified free (runner-ups — same checks passed)

| Project | Issue | Date | Effort | Verification line (25 Dec 2026) |
|---|---|---|---|---|
| Jetty | [#16311](https://github.com/jetty/jetty.project/issues/16311) — allow customization/rejection of FCGI header names via an overridable method in `HttpClientTransportOverFCGI` (`Enhancement`, author sbordet) | 23 Dec 2026 | S | OPEN · unassigned · 0 comments · no PR xref/search · no claim |
| Jetty | [#16292](https://github.com/jetty/jetty.project/issues/16292) — core resource handling returns 500 not 404 for `InvalidPathException` (author joakime) | 16 Dec 2026 | M | OPEN · unassigned · 1 comment (maintainer says it tracks the deferred core work split from PR #16190; #16190 is the *related* open PR, **not** a fix for this) · no claim |
| Wicket | [#2108](https://github.com/apache/wicket/issues/2108) — release sources: third-party files missing from `.rat-excludes` + three files without ASF header | 11 Dec 2026 | S | OPEN · unassigned · 0 comments · no PR xref/search · author dashorst (Wicket maintainer) — release/legal chore |
| Wicket | [#2109](https://github.com/apache/wicket/issues/2109) — keep only each line's own changelog on its branch | 11 Dec 2026 | S | OPEN · unassigned · 0 comments · no PR xref/search · author dashorst (Wicket maintainer) — release script/changelog chore |
| Shiro | [#2953](https://github.com/apache/shiro/issues/2953) — Quarkus + Helidon + native-image support (CDI build-compatible extension etc.), labels `java,help-wanted,valid` | 9 Nov 2026 | L | OPEN · unassigned · 0 comments · no PR xref · author lprimak (Shiro maintainer) — large design/multi-module feature |

**Read this before claiming:** Wicket's two free items are release engineering, not HTML/UI work. Shiro #2953 is a real maintainer-blessed checklist but a multi-week effort in a security framework. Neither beats Jetty #16314 for a first PR.

---

## Scorecard — 12 candidates

| Project | Stack (file evidence on default branch) | Activity (25 Dec 2026) | Issue platform | Gates (read from repo) | Free issue? | Verdict |
|---|---|---|---|---|---|---|
| **[Eclipse Jetty](https://github.com/jetty/jetty.project)** | Servlet/Jakarta EE container; JSP via Apache Jasper. Tree: 93 `.jsp`, 126 `.html`, 625 `.xml` | pushed 23 Dec 2026; 4,113★; 218 open issues, 67 open PRs | **GitHub Issues** (CONTRIBUTING says so) | **ECA required before any contribution**; PRs target 12.1.x/12.0.x branches; contribution guide online | **YES — #16314, #16257, #16298, #16311, #16292** | **TOP — start here** |
| **[Apache Tomcat](https://github.com/apache/tomcat)** | JSP engine (Jasper) + Servlet/Catalina. Tree: 380 `.jsp`, 59 `.jspx`, 102 `.html`, 5 `.xhtml` | pushed 25 Dec 2026; 8,298★ | **GitHub Issues OFF** → ASF Jira `TOMCAT` + `dev@tomcat.apache.org` | ASF; no GitHub starter queue (n/v) | none via GitHub | **Jira-only** — literal JSP, but no grab-an-issue flow |
| **[Apache Wicket](https://github.com/apache/wicket)** | Java component framework, plain HTML markup. README: "plain Java and HTML"; tree: **1,396 `.html`**, 44 `.xml` poms | pushed 25 Dec 2026; 803★; 58 open issues, **81 open PRs** | **GitHub Issues** active (open issues run to #2261 on 24 Dec; issues date from at least #1487, Jun 2026) | ASF; README: PRs land on `master` first, then cherry-pick to release lines; no CONTRIBUTING.md in repo; AI policy n/v | **GFI: 0 clean** (4 unassigned `good first issue`, all claimed in comments). Fresh batch → PRs in hours. Only #2108/#2109 free (chores) | **Watch** — issue→PR pipeline is extremely fast; HTML repo but no clean code issue |
| **[PrimeFaces](https://github.com/primefaces/primefaces)** | JSF/Facelets. Tree: **815 `.xhtml`**, 837 `.html`; Maven | pushed 25 Dec 2026; 1,952★; 27 open issues, 2 open PRs | **GitHub Issues** | MIT; CONTRIBUTING: focused PRs, tests, issue-first for larger features; no CLA/DCO seen | **No** — no starter labels; #15728 is a maintainer *question*; many "Sponsoring Required Wishlist" funding issues | **Watch** — responsive maintainers, no stocked starter queue |
| **[OmniFaces](https://github.com/omnifaces/omnifaces)** | JSF utility library. Tree: **154 `.xhtml`** | pushed 25 Dec 2026; 314★; **1 open issue** | **GitHub Issues** | CONTRIBUTING: target 5.x; **explicit AI-disclosure rule** (state tool + model; `Co-Authored-By` counts); tests required | **No** — #1068: author has a patch; BalusC commented "Accepted, go ahead :)" on 25 Dec → author-owned | **Watch** — best-maintained JSF lane, zero inventory |
| **[Apache Shiro](https://github.com/apache/shiro)** | Java security framework; Servlet/web + JSP tag support. Tree: 31 `.jsp`, 13 `.xhtml`, 57 poms | pushed 24 Dec 2026; 4,468★; 6 open issues, 2 open PRs | **GitHub Issues** (CONTRIBUTING: issues for defects/features; Discussions for Q&A) | PR must link an issue; `./mvnw verify`; tests; **ICLA or PR licence checkbox**; checkstyle + RAT | **YES but L:** #2953 (`help-wanted`, author maintainer); older: #1576, #1243 | **Watch / long game** — security domain fit; big scope |
| **[Spring PetClinic](https://github.com/spring-projects/spring-petclinic)** | Spring MVC + **Thymeleaf** (`build.gradle`: `spring-boot-starter-thymeleaf`; 12 `.html`) | pushed 14 Dec 2026; 9,806★; **1 open issue** | **GitHub Issues** | No CONTRIBUTING.md at root; Apache-2.0; CLA n/v | **No** — #2718 has "I'd like to work", two closed PRs (#2734/#2759) and more claims | **Reference app, not a starter funnel** |
| **[Apache OFBiz](https://github.com/apache/ofbiz-framework)** | FreeMarker-led widgets + legacy JSP. Tree: **149 `.ftl`**, 2 `.jsp`, 6 Gradle | pushed 24 Dec 2026; 1,191★ | **GitHub Issues OFF** → ASF Jira `OFBIZ` + dev list | ASF; n/v | none via GitHub | **Jira-only** — FreeMarker/HTML legacy ERP |
| **[Apache Struts](https://github.com/apache/struts)** | JSP + FreeMarker views. Tree: 99 `.jsp`, **205 `.ftl`**, 169 `.html`; Maven | pushed 24 Dec 2026; 1,373★ | **GitHub Issues OFF** → ASF Jira `WW` + dev list | ASF; n/v | none via GitHub | **Jira-only** |
| **[Apereo CAS](https://github.com/apereo/cas)** | Spring/Java identity; Thymeleaf HTML views. Tree: **215 `.html`**, 438 Gradle files (no JSP) | pushed 25 Dec 2026; 11,426★ | **GitHub Issues OFF** → PRs + Discussions/mailing list; tracker key n/v | Apereo; n/v | none via GitHub | **Not a GitHub-issue lane** |
| **[Sakai](https://github.com/sakaiproject/sakai)** | JSP-heavy LMS. Tree: **486 `.jsp`**, 1,191 `.html` | pushed 25 Dec 2026; 1,249★ | **GitHub Issues OFF** → Apereo Jira (key n/v) | Apereo; n/v | none via GitHub | **Jira-only; huge** |
| **[Liferay Portal](https://github.com/liferay/liferay-portal)** | JSP + FreeMarker. Tree: **1,099 `.jsp`**, 55 `.ftl`, 476 Gradle files | pushed 25 Dec 2026; 2,273★ | **GitHub Issues OFF** → Liferay's own Jira (issues.liferay.com; key n/v) | Liferay CLA/project rules n/v | none via GitHub | **Jira-only; massive** |

**Also checked, same pattern:** **Apache MyFaces** — JSF, 652 `.xhtml`/23 poms, pushed 24 Dec, 130★, GitHub Issues OFF → ASF Jira `MYFACES`. **Apache FreeMarker** — 187 `.ftl`, 5 `.jsp`, 1,114★, pushed 10 Dec, GitHub Issues OFF → ASF Jira `FREEMARKER`. **Apache Sling** — issues OFF; modular repo, JSP engine is in separate `org.apache.sling.scripting.jsp` repo (counts n/v) → Jira/PR lane. **Joget / OpenWGA** — repositories were not found at the guessed paths; not assessed (n/v).

---

## Reality check — is a "JSP-specific" contribution realistic?

**No — not as a grab-an-issue path for Avanish today.** The projects that literally ship JSP are precisely the ones with GitHub Issues switched off: Tomcat (380 `.jsp`), Sakai (486), Liferay (1,099), Struts (99), OFBiz (FreeMarker + legacy JSP), MyFaces, FreeMarker, CAS. Their work arrives as GitHub **PRs attached to Jira tickets / mailing-list threads**; there is no `good first issue` queue and no way to "claim" a Jira ticket from here without an account and some archaeology. A JSP-specific first PR would be a self-initiated bug (reproduce in Tomcat → Jira → PR) or a docs/example PR — not something this scout can hand over as verified-free.

**What is realistic, in order of distance from his stack:**

1. **Servlet/J2EE server internals — Eclipse Jetty** (the picks above). Direct Servlet API, session, lifecycle, HTTP semantics; professional review; ECA is the only gate. Not JSP tag authoring, but the strongest *Java web* neighbourhood with free issues today.
2. **JSF/Facelets — OmniFaces / PrimeFaces** (`.xhtml` + JSF). The JSF-ish skill transfers 1:1. But OmniFaces currently has exactly one open issue (author-claimed), and PrimeFaces has no starter labels — so this is a **watch-and-notify** lane, not a "go now" lane. OmniFaces' AI-disclosure rule is a real gate.
3. **Wicket (plain HTML markup, Java components)** — the closest literal **HTML** Java framework in this slice, and very active; but 81 open PRs vs 58 open issues shows how fast claims convert. The only free items are release chores (#2108/#2109). Good for a low-risk first Wicket PR — low transfer to his Spring/JSP day-job, moderate learning.
4. **Thymeleaf — Spring PetClinic** is a demo, not a contribution funnel: 1 open issue, multiple claimants and already-closed PR attempts.
5. **React + Java** — no React front end exists in these candidates; Jetty/Wicket/JSF are server-rendered. The React/TS lane is a different scout's slice; nothing here is a verified React option.

**Bottom line:** if "JSP" must be literal, the only honest answer is that it is a Jira/PR lane (Tomcat is the best long game: reproduce → Jira → PR). If "Java web with HTML output" is acceptable, Jetty is the only repo with genuinely free, fresh, non-trivial issues today; OmniFaces/PrimeFaces are the right notification targets; Wicket is the best HTML-framework fallback.

---

## Rejected / watch — with the evidence that disqualified them (25 Dec 2026)

### A. Covered by an open PR (reject; this is the "unassigned but not free" trap)

| Issue | Covering PR(s) | Evidence |
|---|---|---|
| Wicket [#2226](https://github.com/apache/wicket/issues/2226) CSV null shifts columns | **#2228** open | xref; PR title "Fix CSV export when column values are null"; issue also has "I'd like to work on this" comment |
| Wicket [#2225](https://github.com/apache/wicket/issues/2225) document inlined/bundled authorization | **#2229** open | xref; "Document authorization behavior for inlined and bundled resources" |
| Wicket [#2259](https://github.com/apache/wicket/issues/2259) resumable-upload stored-file limits | **#2265**, **#2268** open | both xref (overlapping fixes) |
| Wicket [#2258](https://github.com/apache/wicket/issues/2258) parallel chunks/free space | **#2265** open | xref |
| Wicket [#2261](https://github.com/apache/wicket/issues/2261) DBSC sibling-subdomain cookie | **#2267** open | xref |
| Wicket [#2260](https://github.com/apache/wicket/issues/2260) DBSC WebSocket cross-origin | **#2266** open | xref |
| Wicket [#2154](https://github.com/apache/wicket/issues/2154) quickstart WAR deploy mode | **#2155** open | xref |
| Wicket [#2113](https://github.com/apache/wicket/issues/2113) SBOM per release | **#2116** open | xref |
| Wicket [#2115](https://github.com/apache/wicket/issues/2115) Moderne Category X dependency | **#2116** open | xref (same SBOM PR) |
| Wicket [#2101](https://github.com/apache/wicket/issues/2101) wicket-cdi injection targets | **#2104** MERGED | xref; closed by merged PR |
| Wicket [#2153](https://github.com/apache/wicket/issues/2153) ajaxdownload polling | **#2156** open (also comment claims) | xref; maintainer replied "Ok" to claim |
| Jetty [#16312](https://github.com/jetty/jetty.project/issues/16312) zero-length read blocks | **#16313** open | xref; PR title "Fixes #16312" |
| Jetty [#14362](https://github.com/jetty/jetty.project/issues/14362) virtual-thread pool | **#16207** open | xref |
| Jetty [#15589](https://github.com/jetty/jetty.project/issues/15589) InetAddressPattern tests | **#15609** open | xref |
| Jetty [#9722](https://github.com/jetty/jetty.project/issues/9722) WebSocket MessageSink | **#15974** open | xref |
| Jetty [#8917](https://github.com/jetty/jetty.project/issues/8917) XmlConfiguration method lookup | **#15970** open | xref |

### B. Claimed in comments / assigned / author-owned

- **Wicket `good first issue` label, 4 unassigned — none free:** [#1991](https://github.com/apache/wicket/issues/1991) (claims 23 Nov and 13 Dec; a PR was promised), [#1958](https://github.com/apache/wicket/issues/1958) (claim 21 Nov), [#1956](https://github.com/apache/wicket/issues/1956) (claim + scope proposal 20 Nov), [#1948](https://github.com/apache/wicket/issues/1948) (claimed; a commenter shows it is **already fixed on master** by `9cbec02124`, WICKET-6938 — do not use).
- **Wicket #2208** (invalid `jakarta.xml.parsers` Import-Package) — comment claim with a concrete plan (Maneet7805, 21 Dec); no PR yet but claimed in thread.
- **Wicket #2254** (AbstractCrypt logs plaintext on failure) — comment claim 24 Dec; no xref PR yet.
- **Wicket #2086** (resumable upload review list) — author says "The copy has fixes for them, which I can turn into a PR" → author-owned; skip.
- **Jetty #16305** (`HttpField.getValueList()` regression) — claim comment with a proposed fix location (21 Dec) — effectively claimed.
- **OmniFaces #1068** (avoid allocations on CDN misses) — author has the patch; BalusC: "Accepted, go ahead :)" (25 Dec). Watch the PR, don't duplicate.
- **Shiro #3037** (pluggable YAML/TOML/JSON config) — **assigned** to lprimak + bmarwell; not free.
- **Spring PetClinic #2718** — several "I'd like to work on this" comments, PRs #2734/#2759 closed 14 Dec and more people asking; the only open issue, not free.
- **PrimeFaces #15728** ("Can we rename styleClass to class?") — a maintainer question, not a task. "Sponsoring Required Wishlist" issues (#14930, #13677, #13497, #13496, #11251, #11250, #11249) are funding asks, not contributor work.

### C. Older free-but-stale (not recommended, listed for completeness)

- **Jetty** unassigned `Help Wanted` leftovers: #12795 (2025, 3 comments), #11765 (2024), #9209 (2023), #6067 (2021), #5827 (2020), #5092 (2020) — old and/or comments unchecked; none fresh. The fresh `Help Wanted` items (#15589, #14362) already have PRs.
- **Shiro** `help-wanted` #1576 (2024, 9 comments) and #1243 (2023, 6 comments) — old, large, comment threads not fully read; #2953 is the current one.

---

## Best place to start

1. **Sign the Eclipse Contributor Agreement now** (5 min; email must match the GitHub email) — without it a Jetty PR cannot be accepted.
2. **Reproduce Jetty #16314** with the servlet in the issue on `12.1.16` / ee11 (or current 12.1.x), then write the failing test around `ServletApiRequest.getSession`. Post a short comment: "Reproduced on 12.1.16: …; plan: fix in `ServletApiRequest.getSession(boolean)` + regression test; ECA signed." Wait for a maintainer nod before a large PR. First PR: S–M, one servlet class + test.
3. **In parallel (no claim needed): read #16257.** If #16314 stalls for >1 week, switch to #16257 — the fix contract is already written by a committer. Then #16298 / #16311 (`HttpClientTransportOverFCGI` override) as follow-ons.
4. **Set one notification:** OmniFaces `issues` + PrimeFaces `issues` (no GFI label — watch new bug reports, not the label). They are the best JSF lane; new issues are rare, so a fresh one is likely unclaimed. If Wicket appeals, take #2108 (S, release hygiene) to establish a track record before the next fresh HTML issue lands — expect its code issues to be claimed within hours.
5. **Don't** burn time on Tomcat/Struts/OFBiz/Liferay/Sakai/MyFaces/FreeMarker GitHub issue searches — there is no issue queue there. If Tomcat is the goal, the path is: reproduce a Jasper/Catalina bug → ASF Jira `TOMCAT` → PR referencing the Jira key.

**Re-verify before commenting:** `gh issue view N --repo R --json state,assignees,comments` + GraphQL cross-ref + `gh pr list --state all --search N`. Issues move daily; this file is a 25 Dec 2026 snapshot.

---

*Sources: GitHub repo metadata, git trees, issue/PR pages and raw CONTRIBUTING/README files read 25 Dec 2026 via `gh` and `raw.githubusercontent.com`. Companion files: [`AVAILABILITY-CHECK.md`](AVAILABILITY-CHECK.md) · [`PROJECT-SHORTLIST.md`](../PROJECT-SHORTLIST.md).*
