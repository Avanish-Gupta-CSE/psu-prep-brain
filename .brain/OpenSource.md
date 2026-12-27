# Open Source & Skill-Maintenance Track — Resume Point

**Last updated:** 25 Dec 2026 (IST) · **Status:** parallel to exam prep, not a replacement for it.
**Owner:** Avanish Kumar Gupta — Software Developer, UCO Bank DIT, Kolkata (joined Sept 2026; ~10:00–18:00) · ~4–6 focused h/week for OSS.
**Hub:** [`OpenSource/README.md`](../OpenSource/README.md) · **Board:** [`docs/opensource/index.html`](../docs/opensource/index.html) (`OpenSource/board.json` is source of truth) · **Plan:** [`OpenSource/SPRINT-01.md`](../OpenSource/SPRINT-01.md).

> **Note for future agents:** the exam files in `.brain/` were last updated **18 Sept 2026** (HAL/IOCL sprint era). The user says he is now working at UCO Bank. Do **not** assume the September exam priorities or dates are current — ask/verify before acting on them. This file is the canonical resume point for the OSS growth track.

## Where things stand (25 Dec 2026, 21:05 IST)

- **ClickStack PR #4028 is OPEN** (branch `agent/fix-4027-multi-json-alias`, commit `eae6687`). Claim comment posted; fork pushed; `needs-vouch`; mergeable; all bots clean. Waiting for maintainer `/vouch`. Packet: `OpenSource/CLICKSTACK-4027.md`.
- **Correction:** Moto #10710 (open PR #10497), Spring Modulith #1048 (PR #1641), Ghost #33737 (PR #33815) are **not free** — do not take. ("linked PR" UI missed PRs that mention the issue only in text.) The earlier "clean" list below is historical.
- **New scout wave running (25 Dec):** Java+React, JSP/HTML/J2EE, TS/React/Node, Python/cloud — files `OpenSource/research/{java-react,jsp-html,ts-node,python-cloud}-scout.md`. Next: pick genuinely free issues (claim-check includes open PR text search), assign implementers, claim + PR.

## Where things stand (22 Dec 2026)

- **Not a first-PR problem — a revive-and-rhythm problem.** Public GitHub audit: 50 PRs authored, 28 merged, **4 external merges** (Checkstyle #18765, #18780, #19231; Joplin #14752), **6 external PRs open** (Rocket.Chat #39641–#39644; JSON Schema tour #210; website #2171). Last external merge: 16 Mar 2026.
- **The queue:** Rocket.Chat #39643 is closest (CLA signed 2 Dec 2026; inline bot comment addressed). `#39642`/`#39644` are small (+7/−2, +9/−1); `#39641` is a type cleanup. JSON Schema tour #210 is mergeable clean with reviewer feedback addressed; website #2171 needs the PR-template field fixed. Details: `OpenSource/OPEN-PRS.md`.
- **Board:** 33 cards across S0/S1/S2/backlog; S0 = "Audit & choose" (22–28 Dec), S1 = "Revive & land" (29 Dec–11 Jan), S2 = "Grow the lane" (12–25 Jan), S3 provisional (26 Jan–8 Feb). WIP: 1 in progress + 1 PR open. Use Export JSON → `OpenSource/board.json` → `python3 OpenSource/build_board.py`.
- **Second-pass availability check (22 Dec):** `open + unassigned` is not `free` — most labelled GFIs are already claimed via linked PRs/comments (Testcontainers #8797 has 5 linked PRs; Backstage #35281 has one; Checkstyle #21417 has a merged PR + file claims). Evidence: `OpenSource/research/AVAILABILITY-CHECK.md`. **Genuinely clean right now:** Moto #10710 (Python/AWS; 0 comments, fresh), Spring Modulith #1048 (Java/Spring; maintainer-welcomed), Argo #13610 (join a slice), Airflow #21900/#46293 (propose). Checkstyle: scan `approved` + comments (not #21417). Project-first watch picks: Testcontainers Java, Backstage, Micrometer, OpenSearch, Keycloak. Long game: Apache Fineract (Jira only). Do not start: LocalStack (archived), claimed GFIs, Spring Boot/OpenRewrite/SkyWalking/ShardingSphere/Calcite (0 open starter issues).
- **25 Dec — stack-matched pick (specific ask: TS + React + Node + SQL + Docker + logs + CI/CD + cloud):** read `OpenSource/STACK-MATCH.md` (visual page: `OpenSource/stack-match.html`). **Primary: ClickStack** (`ClickHouse/ClickStack`, formerly HyperDX; TS/React 19/Node/Express/ClickHouse SQL/Docker/CI/ClickHouse Cloud; MIT; no CLA) with one verified-free fresh bug **#4027** (open, unassigned, 0 comments, no linked PR; comment first, need `Accepting PR`/go-ahead, first PR gets `needs-vouch`). **#4016 is reporter-claimed** ("I'd like to work on this") — do not take. **Submitted 25 Dec:** cloned to `OpenSource/repos/ClickStack`, branch `agent/fix-4027-multi-json-alias`, commit `eae6687`; regression test + fix + changeset; 3,927 common-utils tests pass. Claim comment posted; fork pushed; **PR #4028 open** (needs-vouch, mergeable, check-pr + Cursor Bugbot pass; claude-review/deep-review pending; Vercel needs team auth — non-UI). Bots clean (claude-review no issues; deep-review no critical issues; check-pr/Cursor Bugbot pass; Vercel team-auth fail is non-UI/ignore). **Awaiting maintainer /vouch (1–2 days); no changes requested.** Next: watch PR for vouch/review, reply to comments, push follow-up commits (no force-push); keep one open PR. Packet: `OpenSource/CLICKSTACK-4027.md`. **Knex-exact fallback: Ghost** (Knex + React admin + Node + Docker + Actions + AWS S3; free **#33737**; broad licence-grant clause; #34335 is a security-adjacent SQL-leak report). **Excluded:** Trigger.dev (vouch before PR), Activepieces (paused outside PRs), Backstage (no free code starter), Strapi (CLA), Dokploy (watch). Board cards `oss-030`–`oss-033`.
- **Agents:** `.github/agents/oss-scout.agent.md`, `oss-implementer.agent.md`, `oss-reviewer.agent.md`; prompts + cadence + DoR/DoD in `OpenSource/CONTRIBUTION-OS.md`. Human posts every comment/PR and runs the tests.
- **Scrum board:** the user's existing GitHub Project board lives with the work project (`digital-eoi-module/scripts/board.sh`, GitHub Issues); it was **not** touched. This OSS board is separate and repo-native because `gh` auth was invalid at audit time. If the user wants OSS cards in a GitHub Project later: re-auth `gh`, create issues, and add them there.

## Carry-forward queue (next session)

1. Read `OpenSource/README.md` + `OpenSource/SPRINT-01.md`; check the date against S0/S1/S2.
2. Ask the user what actually happened (did he join UCO? did he do S0/S1? any PR merged?). Update `OpenSource/board.json` + `SKILL-LOG.md` with evidence — **only merged work** goes in the skill log.
3. Re-verify any issue/PR link before relying on it (snapshot = 22 Dec 2026).
4. Keep the rule: **no new repo until the 6 open external PRs are merged, closed, or parked**.
5. Next fresh session with nothing done: run the S0 audit + pick grow lane + backup first; the rest rolls.
6. Never use UCO Bank code/data/credentials/internal docs or office devices/network for OSS; personal identity/time/accounts only; check licence/CLA/AI policy; no agent-posted comments or unverified test claims.

## Files added 22 Dec 2026

`OpenSource/{README,PROJECT-SHORTLIST,OPEN-PRS,CONTRIBUTION-OS,SPRINT-01,SKILL-LOG}.md`, `OpenSource/board.json`, `OpenSource/build_board.py`, `OpenSource/research/{jvm-banking,js-node,python-cloud,AVAILABILITY-CHECK}.md`, `docs/opensource/index.html`, `.github/agents/oss-{scout,implementer,reviewer}.agent.md`, `.brain/OpenSource.md`.

*Updated: 22 Dec 2026.*


## 25 Dec later — parallel wave
- **Kaneo PR #2479** open (React/TS; 14/14 tests; 2 commits, Avanish-only author; `mellon: review` label from prose detector; issue #2423 already flagged 17 Dec). Qodo’s 2 fixes pushed (translations + hidden-link focus). Do not add `i-didnt-check-my-work.md` (AGENTS.md honeypot, PR #1812).
- **Jetty #16257** tested commit 6a3018f pushed to fork; PR awaits user signing Eclipse ECA.
- OpenMetadata #41687 (commit 15f33513) + Terraform AWS #52039 (b333b234) are saved as patches in `OpenSource/patches/`; tests unverified (disk/environment), Shipping gate for OM; do not open unverified PRs.
- Board cards 034–037 added.

## Remote sessions — Mac host → Lenovo laptop (set up 27 Dec 2026)

- **OpenCode stays the host on the Mac** (background service on `127.0.0.1:49374`, v2.6.6). The Lenovo (personal Windows laptop, same Wi-Fi) is the client in a browser; sessions, repos, toolchains and `gh` auth all stay on the Mac.
- **LAN access is a launchd proxy** (`~/Library/LaunchAgents/com.avanish.opencode-lan-proxy.plist` → `~/.local/share/opencode-lan-proxy/proxy.py`, Python, KeepAlive): listens on `0.0.0.0:49375` and forwards to `127.0.0.1:49374`. Chosen so LAN access does NOT restart the live OpenCode service/session. Survives reboot. Check: `lsof -nP -iTCP:49375 -sTCP:LISTEN` shows `*:49375`.
- **Pair the Lenovo (fresh 5-min link):** on the Mac run `~/.local/bin/lenovo-pair` — mints a one-time link using the app's 2.6.6 CLI (brew `opencode` is 2.4.4), writes `~/.local/share/opencode-lan-proxy/current-pair-url.txt`, copies the full link to the Mac clipboard. On the Lenovo open **`http://192.168.1.31:49375/go`** → 302 to the current pair link, or paste the full link. Link is single-use, 5 min. After pairing the browser stays signed in (token up to 400 days) — bookmark `http://192.168.1.31:49375`.
- **Mac IP:** `192.168.1.31` (`ipconfig getifaddr en0`; may change after a router reboot — `lenovo-pair` resolves it fresh; update the bookmark if the IP changes).
- **Turn LAN access off/on:** `launchctl bootout gui/$(id -u)/com.avanish.opencode-lan-proxy` (off); re-enable with `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.avanish.opencode-lan-proxy.plist`. Native alternative when no live session must be preserved: `opencode service set hostname 0.0.0.0` then `opencode service start` (binds 49374 directly; revert with `hostname 127.0.0.1` + `start`). Do not run both at once.
- **Revoke all paired browsers:** `opencode service set password "<new-long-secret>"` then `opencode service start` (restarts the service, signs out every paired browser).
- **Away from home (relay fallback):** `opencode service set hostname 127.0.0.1`, `opencode service start`, `opencode pair --remote` → open the `https://…opentunnel.xyz/...` link. Consent accepted 21 Dec 2026; tunnel valid to 21 Mar 2027. Needs internet and a service restart.
- **Keep the Mac reachable:** plug in AC and run `caffeinate -dimsu` while working from the Lenovo; leave the lid open (OpenCode only holds sleep during an active session).
- **Windows side:** clone `https://github.com/Avanish-Gupta-CSE/psu-prep-brain.git` as `PSU-Prep` under `%USERPROFILE%\Documents\Projects\Personal` (public repo — no login needed; read-only mirror, `git pull --ff-only`). `OpenSource/repos/` is gitignored and not cloned. Mac `PSU-Prep` is the single writer; last remote push = `58ba9ce` + this note (27 Dec 2026) added the OSS track.
- **Old DSH session** `session-c09510ab-c81e-4ed2-9d5e-2000a3f4098c` (DeepSeek Harness) does not appear in OpenCode; its output is the files in `OpenSource/` and this note.
