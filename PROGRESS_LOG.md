# Progress Log

Newest entries at the bottom. Each entry: what was done, what was verified, what is next.
This file is the resume point for any future session.

## 2026-11-27 — Session 1

### Environment audit
- Workspace was empty (session folder created by the Claude desktop app).
- System PHP 8.0.30 (XAMPP) too old for Laravel 13. With user approval, downloaded portable
  PHP 8.4.28 NTS x64 (`php-8.4.28-nts-Win32-vs17-x64.zip`, 33.74 MB) from `downloads.php.net`,
  SHA256 verified (`c1f92805…ac1ed`), extracted to `.tools/php84`, `php.ini` from `php.ini-development`
  with curl, fileinfo, gd, intl, mbstring, openssl, pdo_mysql, pdo_sqlite, sqlite3, zip, sodium, exif enabled.
- Composer 2.7.6, Node 22.19, npm 10.9, Python 3.12, Git 2.55 available. Docker daemon off. No `gh` CLI.
- Hosting: user has Spacefast team. Docs reviewed — no PHP/Laravel runtime documented. See `DEPLOYMENT_TRACKER.md`.

### Planning
- Created master docs: PORTFOLIO_MASTER, PROJECT_REGISTRY, ROADMAP, PROGRESS_LOG, DEVELOPMENT_STANDARDS,
  SECURITY_STANDARDS, DEPLOYMENT_TRACKER.
- Library research for SIMPEG Lite (Packagist API, 2026-11-27):
  laravel/framework 13.44.1 (MIT, PHP ^8.3), maatwebsite/excel 4.0.7 (MIT, Laravel 12/13),
  barryvdh/laravel-dompdf 3.1.2 (MIT), spatie/laravel-activitylog 5.1.5 (MIT, **PHP ^8.4** → not used, own audit table instead),
  spatie/laravel-permission 8.5.1 (MIT → not needed for 3 fixed roles).

### Blockers found and fixed
- Portable PHP had no CA bundle → Composer TLS error `self-signed certificate in certificate chain`.
  Fix: copied Git for Windows CA bundle to `.tools/php84/extras/ssl/cacert.pem`; `php.ini` reads it via
  `${PHP_CA_BUNDLE}`, which `.tools/env.sh` exports (portable if the folder moves).
- First `composer create-project` hung in `unzip` (>300 s) inside the very long temporary session path
  (risk of Windows 260-char MAX_PATH). Decision with user: move the whole portfolio to **`D:\government-portfolio`**.

### Resume point
- Next: `cd D:\government-portfolio`, `source .tools/env.sh`, then
  `composer create-project laravel/laravel projects/01-simpeg-lite "^13.0"` (folder exists and is empty — remove it first),
  then follow `docs/RESEARCH_01_SIMPEG_LITE.md` and write the SIMPEG product spec / architecture / DB design / design system.

## 2026-11-27 — Session 1 (continued, D:\government-portfolio)

### Decisions
- Composer extraction hung in the long temporary path → portfolio moved to `D:\government-portfolio` (user choice).
  The app copied the files partially (PHP binaries missing) → PHP 8.4.28 re-downloaded (same SHA256) and reconfigured.
- **User decision: TypeScript on Spacefast for all 10 apps** (free hosting). Spacefast docs read in full
  (`docs/RESEARCH_SPACEFAST_PLATFORM.md`): Laravel/PHP not supported. Laravel work stopped before any app code was written.

### SIMPEG Lite — built, tested, deployed
- Stack: Hono + zod API (worker), Vite MPA + Bootstrap 5.3 + Chart.js, jsPDF/write-excel-file, D1-style DB interface with
  SQLite (local/tests) and mysql2 (parity tests) adapters, dialect-aware migrations, synthetic seed.
- Features: see `PROJECT_REGISTRY.md`.
- Tests: 45/45 on SQLite; 42/42 API tests on an isolated MariaDB 10.4 (`.tools/mariadb-test`, port 3307); typecheck clean;
  `npm audit` 0 vulnerabilities; manual browser checks desktop + mobile.
- Security review: 3 issues found and fixed (demo-account lock-out, login redirect loop, LIKE escape portability).
- Spacefast: CLI login approved by the user; Space `simpeg-lite-demo` published (public, noindex), env vars set
  (SETUP_TOKEN secret via stdin; token kept in `projects/01-simpeg-lite/.setup-token`, git-ignored), seeded, verified.
  Production-only fixes: 256 bound-parameter limit (v5), ISO date normalisation (v6). Demo data reset afterwards.
- **Live: https://simpeg-lite-demo.space.fast/**

### Incident (reported to the user)
- During a tablet-viewport check, a browser batch ran in the tab where the user was signing in to Spacefast with Google:
  it navigated that tab away and sent one request with the synthetic demo credentials to `accounts.google.com` (HTTP 400).
  No user data was involved. Rule added to `DEVELOPMENT_STANDARDS.md`: test only in a dedicated tab.

### Blocked
- User asked for better logos for all apps made with the connected Canva. Both `create-design` and `generate-image`
  returned `quota_exceeded` (Canva credit quota) on 2026-11-27. Waiting for the user's choice (top up / wait / hand-made SVG).

### Resume point (superseded below)
1. Logos — done, see next entry.
2. Git init + GitHub remote (needs user go-ahead; `gh` CLI not installed).
3. Start Project 02 LaporWarga by copying the SIMPEG skeleton.

## 2026-11-27 — Logos (user chose hand-made SVG after Canva quota error)
- `brand/build_logos.py` generates, per app, `icon.svg`, `logo.svg`, `logo-on-dark.svg`, `wordmark-on-dark.svg` into
  `brand/logos/<slug>/` (40 files, all XML-validated). Wordmarks are outlined paths from Plus Jakarta Sans (OFL).
  Each app has its own palette + glyph (ID card, megaphone bubble, database+chart, archive box, village house,
  target, map pin, box+QR, queue ticket, gauge). Preview: `brand/preview.html` (serve `brand/` over http).
- SIMPEG Lite: favicon, sidebar icon and login-page logo replaced (`public/brand/*`), build + tests run,
  republished as Spacefast v7 (first background publish printed nothing and did not ship; re-run succeeded). Verified live: `/brand/icon.svg` 200 image/svg+xml, favicon 200, login page references `brand/logo-on-dark.svg`, `/api/health` OK.

### Resume point
1. (Done) v7 live with new logo.
2. Git init + GitHub remote (needs user go-ahead).
3. Start Project 02 LaporWarga from the SIMPEG skeleton, using `brand/logos/02-laporwarga/`.

## 2026-11-27 — Project 02 LaporWarga (built + deployed)
- Code: `projects/02-laporwarga` (SIMPEG skeleton reused). Public submit (guest/anonymous/citizen, honeypot, 5/h per IP,
  evidence ≤3 files), ticket + one-time tracking code (hash stored), public tracking (throttled, no internal notes),
  public statistics (trend, SLA compliance), workflow baru→diverifikasi→diproses→selesai/ditolak with role rules,
  internal notes vs public responses, citizen comments, attachments authz, Excel export, master data, users, audit log.
- Tests: 36/36 on SQLite and 36/36 on MariaDB 10.4. Typecheck + build clean. Browser QA: landing, submit, track,
  supervisor verify, dashboards, overdue filter, citizen pages, statistics.
- **Live: https://laporwarga-demo.space.fast/** (Space `laporwarga-demo`, v1 + env vars; seeded 220 reports; health/stats verified).
  Setup token in `projects/02-laporwarga/.setup-token` (git-ignored).

### Completed afterwards (same day)
- Local dev servers, MariaDB and the brand preview server stopped.
- Live end-to-end check: citizen submission with PDF → tracking → supervisor verify → officer start/note/resolve →
  citizen view (no internal note) → byte-identical download → RBAC 403 → headers. Demo data reset afterwards.
- Docs written: README, PRODUCT_SPEC, ARCHITECTURE, DATABASE_DESIGN, API_DOCUMENTATION, DESIGN_SYSTEM, USER_GUIDE,
  TEST_REPORT, SECURITY_REVIEW, DEPLOYMENT, OPEN_SOURCE_ATTRIBUTIONS. Added demo-account protection test (37/37 SQLite).
  Removed unused jspdf dependencies. Registry / tracker / roadmap updated.

### Resume point
1. Project 03 SatuData Daerah: dataset catalog, metadata, CSV/Excel upload + validation, approval workflow, charts,
   downloads, read-only API — reuse the 02 skeleton; logo in `brand/logos/03-satudata-daerah/`.

## 2026-11-27 — Git & GitHub
- User choices: commit identity = existing global git config; GitHub CLI via portable download; public repos.
- `gh` 2.106.0 (official release zip, SHA256 verified against `gh_2.106.0_checksums.txt`) in `.tools/gh/bin/gh.exe`;
  login via device flow as `asammanis89` (token in Windows keyring); `gh auth setup-git` used as credential helper.
- Repos (one per project, `.gitattributes` forces LF; staged files scanned: no `.env`, `.setup-token`, DB files, `dist`, tokens):
  - https://github.com/asammanis89/government-portfolio (master docs, research, `brand/`; ignores `projects/*/`, `.tools/`, `.claude/`)
  - https://github.com/asammanis89/simpeg-lite
  - https://github.com/asammanis89/laporwarga
- Future projects: `git init -b main` in the project folder, then
  `../../.tools/gh/bin/gh.exe repo create asammanis89/<name> --public --source . --remote origin --push`.
- Note: GitHub will require 2FA on this account from 2026-12-23 (shown on the account security page).

### Resume point
1. (Done) Project 03 — see next entry.

## 2026-11-27 — Project 03 SatuData Daerah (built, tested, deployed, pushed)
- Code `projects/03-satudata-daerah` (skeleton from 02). Shared `src/shared/table.ts` (CSV parser, type inference, Indonesian notation,
  cleaning, quality score) used by browser and worker; XLSX read in the browser with read-excel-file and converted to CSV;
  rows stored as typed JSON chunks (200 rows); DCAT-style metadata; producer → walidata workflow with versions; public `/api/v1` with CORS.
- Python `tools/datacheck.py` (stdlib) mirrors the rules; `tests/parity.test.ts` caught 2 real discrepancies (rounding, dotted thousands) — fixed.
- Tests: 44/44 SQLite, 44/44 MariaDB, 9/9 Python. Browser QA found 3 UI issues (year formatting, default chart aggregation,
  misleading locale warning) — fixed. Live: https://satudata-daerah-demo.space.fast/ (seeded, end-to-end checked, demo reset).
  One transient Spacefast `503 usage_unavailable` observed during live checks.
- Repo: https://github.com/asammanis89/satudata-daerah

### Resume point
1. Project 04 ArsipDigital (archive classification, metadata, versioning, loan simulation, reports) — reuse the 03 skeleton
   (versions/events/chunks patterns fit document versioning); logo in `brand/logos/04-arsipdigital/`.

## 2026-11-27 — Redesign of 01–03 with the user's design skills
- User feedback: "API" in SatuData's main nav was unnecessary, and the three apps looked like one template.
- Ran `ui-ux-pro-max --design-system --persist` per app (MASTER.md committed in each repo) and the `vectorlab-ux-skills:anti-slop`
  checklist. Each app now has its own concept, shell and type (table in `DEVELOPMENT_STANDARDS.md` → Design process):
  - 03 SatuData Daerah: statistical bulletin (Newsreader + IBM Plex), masthead + tabs, catalogue as a ruled register.
    API moved to the footer ("Untuk pengembang") and dataset pages. `/v1/stats` popular list now includes the producer acronym.
  - 02 LaporWarga: single-column service counter (Atkinson Hyperlegible), dark staff task bar with a collapsible menu.
  - 01 SIMPEG Lite: Swiss register (square, dense), light sidebar, typographic sign-in page.
- Checks: typecheck + tests (SIMPEG 45/45, LaporWarga 37/37, SatuData 44/44 on SQLite; MariaDB suites not re-run because no
  server code changed except one SELECT column in SatuData), builds, anti-slop grep empty, browser QA at 1280 px and 375 px
  (one gutter overflow found and fixed in SatuData), contrast computed. Republished: SIMPEG v8, LaporWarga v5, SatuData v6;
  live home pages and `/api/health` verified. All three repos pushed.

### Resume point
1. Project 04 ArsipDigital — start with the design process in `DEVELOPMENT_STANDARDS.md` (new concept/shell/type), then build
   (archive classification, metadata, versioning, loan simulation, reports); logo in `brand/logos/04-arsipdigital/`.

## 2026-11-28 — Pinterest redesign, theme switch, GSAP motion, admin "Tampilan Situs" (apps 01–03)
- User rejected the 2026-11-27 editorial/minimal designs. Pinterest references (no login: 6 + 4 pins visible) → user picked
  SIMPEG dark navy + colour tiles, SatuData light banner dashboard; LaporWarga navy portal (my pick, user had no preference).
  Palettes from Pinterest: SIMPEG "Indigo Night", LaporWarga "Emerald Green", SatuData "Inter" blue. Photos from Unsplash (licence + credit
  in each app's OPEN_SOURCE_ATTRIBUTIONS).
- Every app: light/dark switch (`public/theme-init.js`, `lib/theme.ts`), GSAP 3.15 + ScrollTrigger motion (`lib/motion.ts`), CSS page
  transitions/ripple/shake, copy pass with humanizer-id, API jargon moved behind "Untuk pengembang aplikasi".
- Admin "Tampilan Situs" (`lib/site-overrides.ts` + `app/site.html`): banner/hero photo and texts stored only in the admin's browser
  (IndexedDB/localStorage), as on the user's desain-web demo; JPEG/PNG/WebP ≤ 2 MB by magic bytes, SVG rejected.
- Worked as the brief's team: /graphify of the brief + master docs (graphify-out/, git-ignored; brief copy in docs/reference/, git-ignored)
  gave 10 roles / 9 phases; Architect wrote the shared modules, 3 Frontend subagents built the admin pages in parallel, QA/Security/
  DevOps/Docs done here. Specs/plans: docs/superpowers/.
- Tests: SIMPEG 57/57, LaporWarga 49/49, SatuData 56/56 (SQLite); builds ok; npm audit 0. Live: SIMPEG v10, LaporWarga v6, SatuData v8.
- Fixed master docs flagged by the graph: SECURITY_STANDARDS (was Laravel/bcrypt), DEVELOPMENT_STANDARDS identity table + mandatory
  theme/motion/Tampilan Situs rules for apps 04–10.

- Revision (same day): user said the dark colours looked "AI" → neutral charcoal dark in all 3 apps, purple/indigo removed,
  SIMPEG accent saffron. Live: SIMPEG v11, LaporWarga v7, SatuData v9.


## 2026-11-28 — Project 04 ArsipDigital (built, tested, deployed) + overflow dropdowns in all apps
- User rules: **two colours only** from project 04 (picked forest green #1F4D3A + kraft cream #D8C39A); apps 01–03 unchanged in palette.
- Team flow: Architect (scaffold from app 03, `src/shared/constants.ts`, API contract `docs/API_DOCUMENTATION.md`) → Backend and
  Frontend subagents in parallel → QA/Security here → DevOps → Docs subagent. Spec: docs/superpowers/specs/2026-11-28-arsipdigital-design.md.
- Features: uploads (PDF/JPG/PNG ≤ 2 MB, magic bytes) with versions, auto codes `{class}/{unit}/{year}/{seq4}`, access levels
  biasa/terbatas/rahasia with per-unit rules, loan simulation (one open loan per archive via unique column, overdue computed),
  reports with Excel/PDF export, dashboard, Tampilan Situs, theme switch, GSAP motion. Shell: narrow icon rail + top bar.
- Tests: 59/59 SQLite, 59/59 MariaDB 10.4; browser QA (13 pages, create+upload, loan flow, 320/375/1366 px); live checks.
- User request "buttons that don't fit → dropdown, also on mobile": new `src/client/lib/overflow.ts` in all 4 apps (watches flex rows of
  buttons/button groups and the nav bars; folds trailing items into "Lainnya", keeps the main action, restores on resize).
  Also fixed phone overflows (hidden chart tables widening layouts, SatuData header/KPI and topic names, LaporWarga stat cards at 320 px)
  and swallowed aborted cross-page view-transition rejections in `public/theme-init.js`.
- Live: SIMPEG v12, LaporWarga v8, SatuData v10, ArsipDigital v1 (https://arsipdigital-demo.space.fast/).

- READMEs (4 apps + portfolio repo) rewritten for first impressions: real screenshots taken from local dev with puppeteer-core +
  installed Chrome (reduced motion, fresh seed), static flow images in each app's colours (mermaid did not render reliably),
  three large "fitur andalan" shots + compact grid, demo guide; portfolio banner collage (`docs/img/banner.webp`). Verified rendered on
  github.com (light/dark). New public repo: https://github.com/asammanis89/arsipdigital.
- Fixes found while doing this: sign-in theme toggle position (all apps), ArsipDigital approve-days ignored by the API (fixed + test),
  status note optional, `.env.example`, inline code colour (two-colour rule). Live: SIMPEG v13, LaporWarga v9, SatuData v11, ArsipDigital v5.

### Resume point
1. Project 05 DesaHub: Pinterest references first, two colours only, mandatory modules (theme, motion, site-overrides, overflow) copied
   from app 04 (newest), design process + team split as for 04.


## 2026-11-30 — Project 05 DesaHub (designed with Stitch, built, tested, deployed)
- Design (user decision 2026-11-30: Pinterest + Google Stitch only, no ui-ux-pro-max). Stitch MCP first failed ("Incompatible auth
  server") because `~/.claude.json` held a placeholder key; the user set a real key. This session still had the old MCP connection, so
  Stitch was called through its JSON-RPC endpoint with the configured key (never printed). Three directions for home + form
  (A terracotta/olive, B stamp red/ochre, C maroon/sage); **user picked C with more maroon**; Stitch then generated sign-in, tracking,
  dashboard, list, detail and mobile screens. Previews in `projects/05-desahub/docs/design/`. Stitch's extra hue (green checks) and
  invented claims ("enkripsi", "UU PDP", SOP numbers) were dropped when translating to Vite + Bootstrap.
- Note for the user: an API key was pasted into the chat once (before it was set in the config). Treat that key as exposed.
- New shell: maroon top bar + maroon page band, bottom tab bar on phones, master–detail staff list. Fonts Lexend + Public Sans.
  Image: rice terraces cropped from a Stitch-generated illustration (sign with a real-sounding village name and people cropped out),
  captioned as AI illustration.
- Features: 5 letter types with per-type fields, guest/citizen submission with tracking code, workflow with transition token (409 on
  races), yearly letter numbers issued at signing (UNIQUE year+seq + retry), body snapshot, browser PDF + QR verification page, public
  tracking with masked names, register + Excel export, dashboard, letter-type editing, accounts, audit log, Tampilan Situs.
- Tests: 62/62 SQLite, 62/62 MariaDB 10.4.32. The recorded `.tools/mariadb-test` root password is unknown, so a fresh isolated
  MariaDB instance was initialised in the session scratchpad (127.0.0.1:3307, root without password) for the parity run.
- Browser QA: the built-in browser pane stayed in "policy check" for localhost, so QA ran in headless Chrome (puppeteer-core, temporary
  profile): 1366/375/320 px, light + dark, UI flows (guest submit, revision, signature). Fixed 8 layout/validation issues found there.
  Preview config split into `desahub-api` + `desahub-web` in `.claude/launch.json` (the combined `dev.mjs` did not start Vite in the pane).
- Public repo https://github.com/asammanis89/desahub; live https://desahub-demo.space.fast/ (v1, 26 live checks, then re-seeded).
  Spacefast's injected analytics call (`e.spacefast.net`) is blocked by our CSP; left blocked on purpose and documented.

### Resume point
1. Project 06 RencanaKita: Pinterest + Stitch (make sure the Stitch MCP connects at session start), two colours, mandatory modules
   from app 05 (newest).
2. Optional: regenerate the portfolio banner (`docs/img/banner.webp`) with DesaHub included.


## 2026-11-30 — Project 06 RencanaKita (designed with Stitch, built, tested, deployed)
- User request: GSAP, Motion and Lenis are required (plus anything else useful), and the app should carry a regency logo, taken from
  existing government sites and developed further. Copying a real regency emblem was declined (impersonation risk, SECURITY_STANDARDS);
  instead an original emblem for the fictional "Kabupaten Contoh" was drawn following the usual parts of a regional emblem (shield, sun
  with five rays, hills, terraced fields, river, motto ribbon "Rencana Bersama, Hasil Nyata"). Its meaning is explained on the home page.
- Design: Stitch rounds A–C and D–F were rejected by the user ("terlalu template"). The user asked for real regional-government sites as
  reference; several were blocked for automated browsing and were skipped. From the patterns that loaded, the user picked
  **G "Portal Berornamen"** (floating white navbar over a teal ornament band, fan of programme cards, panels with vertical labels).
  Previews in `projects/06-rencanakita/docs/design/` (rejected ones in `ditolak/`). Fonts: Figtree. Colours: teal `#0F5C57` + gold `#D9A441`.
- Motion stack: Lenis synced to the GSAP ticker, GSAP ScrollTrigger (pinned quarter section), SplitText (word reveals), Flip (filters),
  Motion (spring hover/press, `inView`), @formkit/auto-animate (lists). All disabled under prefers-reduced-motion; all bundled from npm.
- Features: programmes/activities/indicators with simulated ceilings, quarterly reports with evidence, verify/return with note (race-safe
  transition token), computed activity status, dashboard, Gantt timeline, SVG map of 12 fictional kecamatan, recap + Excel export, budget
  scenarios, units, accounts, audit log, Tampilan Situs.
- Tests: 51/51 SQLite, 51/51 MariaDB 10.4.32 (same isolated scratchpad instance on 127.0.0.1:3307). Browser QA in headless Chrome at
  1366/375/320 px, light + dark, with the return → fix → resubmit → verify flow; layout fixes recorded in the project's TEST_REPORT.
- Public repo https://github.com/asammanis89/rencanakita; live https://rencanakita-demo.space.fast/ (v1, 30 live checks, then re-seeded).
  Note: re-seeding on MySQL changes record ids (AUTO_INCREMENT is not reset); documented in the project's DEPLOYMENT.md.

### Resume point
1. Project 07 GeoPelayanan: Pinterest + Stitch, two colours (must differ from 01–06), mandatory modules from app 06 (newest).
2. Optional: regenerate the portfolio banner (`docs/img/banner.webp`) with DesaHub and RencanaKita included.


## 2026-12-01 — Project 07 GeoPelayanan (designed with Stitch, built, tested, deployed)
- User requests: the admin side should look different and be easier — **menu on the left**, not on top; and **less text**, more
  pictures/icons, only the essentials. Both recorded in DEVELOPMENT_STANDARDS ("Layout and copy") and in memory.
- Design: Stitch MCP connected directly this session. Three directions (A "Peta Lapangan" orange/olive, B "Atlas Cetak" brick/cream,
  C "Papan Penunjuk Arah" yellow/charcoal); **user picked A**; Stitch then generated the admin dashboard with a left sidebar for A.
  Previews in `projects/07-geopelayanan/docs/design/`.
- Map: Leaflet 1.9 + Leaflet.markercluster 2.0 on OpenStreetMap tiles (ODbL attribution on every map; OSMF tile policy: light use,
  Referer sent, no bulk download). Fictional "Kabupaten Contoh": 8 kecamatan polygons drawn over a rural area of the basemap;
  126 synthetic facilities. Sensitive category (Rumah Aman) is never shown with coordinates or address.
- One coordinate rule set (`src/shared/geo.ts`) for the form, the live check and CSV import (decimal comma, DMS refused, regency and
  kecamatan polygons, swapped lat/lng, precision, duplicates).
- Tests: 49/49 SQLite, 49/49 MariaDB 10.4.32. MariaDB found `sensitive` as a reserved word (column `is_sensitive`) and a too-short
  event action column; both fixed. Browser QA in headless Chrome at 1366/375 px, light + dark, with publish/return/report/filter flows.
- Public repo https://github.com/asammanis89/geopelayanan; live https://geopelayanan-demo.space.fast/ (31 live checks, then re-seeded).
- Spacefast answers some parallel Worker requests with 503 + Retry-After ("answering as many Worker requests as it can"); the browser
  API client now retries GET requests. Apps 01–06 do not have this retry yet.

### Resume point
1. Project 08 AsetKu: Pinterest + Stitch, two colours (must differ from 01–07), left-sidebar workspace, little text; modules from app 07.
2. Optional: backport the GET retry on 503 to apps 01–06; regenerate the portfolio banner with apps 05–07.

## 2026-12-01 · Layout audit, DesaHub green, Tentang pages (apps 01–07)
- Audit of every staff page at 12 widths (1680 → 320 px): menu labels were cut in 03, 05, 06 (links with `overflow:hidden` shrank
  instead of folding), 03 had an 8 px sideways scroll on phones, 06 log filter "Reset" was cut, 07 tables let visually-hidden header
  labels escape (page scrolled sideways on phones) and trimmed names with "…". Fixed in all apps: menu links never shrink, the overflow
  helper also treats a clipped item as overflow and tolerates mixed item heights, `.table-responsive { position: relative }`.
  Re-audit: 0 findings in all 7 apps.
- DesaHub: maroon replaced by leaf green `#2D6A3E` + sage (user: "warna hijau saja"); logo, charts, docs and README screenshots updated.
- New public page `tentang.html` in every app: purpose, before/after, scroll-drawn flow (GSAP ScrollTrigger), roles, feature tiles,
  screenshot gallery, try-the-demo steps; linked from public nav/footer and sign-in pages, and from each README.
- All 7 apps tested (57/49/56/59/62/51/49 pass), pushed, deployed and checked live (Tentang pages 200, no sideways scroll at 1440/390,
  no broken images; RencanaKita admin nav at 1646 px: 0 clipped labels, extra items in "Lainnya").

## 2026-12-01 · Performance pass (apps 01–07)
- Root cause of the "heavy" feel: `startMotion()`'s MutationObserver called `ScrollTrigger.refresh()` on every DOM change, and refresh
  adds/removes a measuring `<div>` in `<body>`, so it re-triggered itself every frame (~100 refreshes/s, even idle). Fixed in all apps:
  the observer disconnects while it works and only reacts to newly added elements (not count-up text, ripples, "Lainnya" moves).
- Apps 04–07: chart.js (~70 KB gzip) now loads only on pages that draw a chart (`chartLib()` in `lib/ui.ts`).
- Measured live, dashboard, CPU 4x, 2 s wheel scroll: layouts 495–668 -> 5–86, script 1.8–2.3 s -> 0.16–0.6 s, main-thread task
  4–5.5 s -> 0.7–2.3 s. RencanaKita home on dev scrolled at ~8 fps (p50 117 ms) before, 60 fps (p50 17 ms) after; Programs page
  slow frames 65 -> 27. Animations unchanged; all tests pass; charts verified drawing on 04–07.
- Left as is: one-time first layout (~180 ms real, font + icon font setup), Lenis smooth scroll and the ornament/photo parallax
  (background-position scrub repaints) in 06 and 01–05. Options if still needed: drop Lenis, move parallax to a transformed layer,
  subset bootstrap-icons.
