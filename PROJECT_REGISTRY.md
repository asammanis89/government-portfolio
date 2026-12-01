# Project Registry

Statuses: PLANNED · RESEARCHING · DESIGNING · DEVELOPMENT · TESTING · SECURITY_REVIEW · READY_FOR_DEPLOYMENT · DEPLOYING · DEPLOYED · BLOCKED

| # | Name | Status | Stack | Progress | Tests | Security review | Deployment | Public URL | Repository | Last update |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | SIMPEG Lite | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Chart.js, Spacefast Functions + DB | All core features implemented, docs complete, SVG logo (v7) | 45/45 (SQLite) · 42/42 API (MariaDB 10.4) · browser + live checks | Done 2026-11-27 (3 findings fixed) | Spacefast v7, verified 2026-11-27 | https://simpeg-lite-demo.space.fast/ | https://github.com/asammanis89/simpeg-lite | 2026-11-27 |
| 02 | LaporWarga | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Chart.js, Spacefast Functions + DB | All core features implemented, docs complete | 37/37 (SQLite) · 36/36 (MariaDB, before last test) · browser + live checks | Done 2026-11-27 | Spacefast v1+env, verified 2026-11-27 | https://laporwarga-demo.space.fast/ | https://github.com/asammanis89/laporwarga | 2026-11-27 |
| 03 | SatuData Daerah | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Chart.js, read/write-excel-file, Python 3 tool, Spacefast | All core features implemented, docs complete | 44/44 (SQLite) · 44/44 (MariaDB) · 9/9 Python · TS↔Python parity · browser + live checks | Done 2026-11-27 | Spacefast v1+env, verified 2026-11-27 | https://satudata-daerah-demo.space.fast/ | https://github.com/asammanis89/satudata-daerah | 2026-11-27 |
| 04 | ArsipDigital | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Chart.js, GSAP, jsPDF, write-excel-file, Spacefast Functions + DB | All core features (uploads + versions, classification codes, access levels, loans, reports, dashboard), two-colour design | 59/59 (SQLite) · 59/59 (MariaDB 10.4) · browser + live checks | Done 2026-11-28 | Spacefast v1+env, verified 2026-11-28 | https://arsipdigital-demo.space.fast/ | https://github.com/asammanis89/arsipdigital | 2026-11-28 |
| 05 | DesaHub | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Chart.js, GSAP, jsPDF, qrcode, write-excel-file, Spacefast Functions + DB | All core features (online requests, workflow, automatic letter numbers, letter PDF + QR verification, tracking, register, letter types), Stitch design C (maroon + sage) | 62/62 (SQLite) · 62/62 (MariaDB 10.4) · browser 1366/375/320 light+dark · 26 live checks | Done 2026-11-30 | Spacefast v1+env, verified 2026-11-30 | https://desahub-demo.space.fast/ | https://github.com/asammanis89/desahub | 2026-11-30 |
| 06 | RencanaKita | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Chart.js, GSAP (ScrollTrigger, SplitText, Flip), Motion, Lenis, auto-animate, write-excel-file, Spacefast Functions + DB | All core features (programmes, activities, indicators, quarterly reports with evidence and verification, dashboard, Gantt timeline, kecamatan map, recap export, budget simulator), Stitch design G "Portal Berornamen" (teal + gold), fictional regency emblem | 51/51 (SQLite) · 51/51 (MariaDB 10.4) · browser 1366/375/320 light+dark · 30 live checks | Done 2026-11-30 | Spacefast v1+env, verified 2026-11-30 | https://rencanakita-demo.space.fast/ | https://github.com/asammanis89/rencanakita | 2026-11-30 |
| 07 | GeoPelayanan | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Leaflet 1.9 + markercluster (OSM tiles), Papa Parse, Chart.js, GSAP, Spacefast Functions + DB | All core features (public map with clusters, filters, density layer, "near me"; facilities with map picker and live coordinate check; CSV import preview/apply; draft → publish workflow; citizen reports; sensitive locations hidden; CSV/GeoJSON export), Stitch design A (orange + olive), left-sidebar workspace | 49/49 (SQLite) · 49/49 (MariaDB 10.4) · browser 1366/375 light+dark · 31 live checks | Done 2026-12-01 | Spacefast v5+env, verified 2026-12-01 | https://geopelayanan-demo.space.fast/ | https://github.com/asammanis89/geopelayanan | 2026-12-01 |
| 08 | AsetKu | PLANNED | TypeScript on Spacefast | 0% | — | — | — | — | — | 2026-11-27 |
| 09 | AntrianPintar | PLANNED | TypeScript on Spacefast | 0% | — | — | — | — | — | 2026-11-27 |
| 10 | KinerjaKu | PLANNED | TypeScript on Spacefast | 0% | — | — | — | — | — | 2026-11-27 |

## 01 — SIMPEG Lite
Features: auth + throttling, 3 roles, employee CRUD (soft delete), search/filters/sort/pagination, position history with
transactional "set as current", education, trainings, document upload/download (signature-checked), Excel/PDF export,
profile PDF, live dashboard statistics, units & positions master data, account management, audit log, demo reset,
demo-account protection, responsive UI, CSP headers.

Remaining:
1. (Done) Logo — hand-made SVG set in `brand/` after Canva `quota_exceeded`.
2. (Done) Git + public GitHub repo.
3. Optional later: Excel import, scheduled demo reset via Spacefast cron.

## 02 — LaporWarga
Features: guest/anonymous/citizen submission with evidence, ticket + one-time tracking code, public tracking, public statistics,
verification/assignment/reject workflow, officer handling with internal notes vs public responses, citizen follow-ups, SLA/overdue,
Excel export, role dashboards, categories/districts, accounts, self-registration, audit log, demo reset.
Remaining: optional email notifications.

## 03 — SatuData Daerah
Features: public catalogue (search, topic/producer filters), dataset page (metadata, columns, preview, quick charts, CSV/XLSX/JSON),
public REST API `/api/v1` with CORS, CSV/Excel upload with shared TS validation + cleaning (Indonesian notation, type inference,
quality score), producer → walidata workflow with versions, topics/producers, accounts, audit log, Python `tools/datacheck.py` (parity-tested).
Remaining: optional API keys/rate limits, geospatial formats.

## 05 — DesaHub
Features: public request form for 5 letter types (guest or citizen account, per-type extra fields, optional attachment), tracking code
and public tracking page (masked name), workflow diajukan → diperiksa → perlu perbaikan/ditolak → menunggu tanda tangan → selesai with
role checks and a race-safe transition token, automatic yearly letter numbers `{type}/{seq}/DS-CMK/{Roman month}/{year}` issued at
signing (UNIQUE year+seq, retry), letter body snapshot, browser-generated A4 PDF with QR to the verification page, outgoing-letter
register with Excel export, staff dashboard, letter-type editing with placeholder check, accounts, audit log, demo reset, Tampilan Situs,
theme switch, GSAP motion, overflow menus, bottom tab bar on phones.
Remaining: optional SMS/WhatsApp notifications (out of scope for the demo).

## 06 — RencanaKita
Features: programmes (`P.NN`) and activities (`P.NN.NN`) per unit and fictional kecamatan with simulated ceilings, indicators
with baseline/target, quarterly reports TW1–TW4 (cumulative progress and realisation that cannot drop, realisation ≤ ceiling, up to
3 evidence files with magic-byte check), draf → diajukan → diverifikasi/dikembalikan with note and race-safe transition token, computed
activity status (belum mulai/berjalan/selesai/terlambat), dashboard weighted by ceiling, Gantt timeline with today line, SVG map of
12 kecamatan, recap by programme/unit/kecamatan with Excel export, budget scenarios ±50 % per programme (never touch ceilings), units,
accounts, audit log, Tampilan Situs. Original fictional emblem "Kabupaten Contoh" (no real regency logo, by design). Motion stack:
Lenis + GSAP ScrollTrigger/SplitText/Flip + Motion + auto-animate, all off under reduced motion.
Remaining: optional RPJMD/Renstra cascading and PDF reports (out of scope for the demo).

## 07 — GeoPelayanan
Features: public map (Leaflet + OpenStreetMap tiles, clustered category pins, search, category and kecamatan filters, density layer per
10,000 residents, "Dekat saya" computed in the browser, detail drawer, route link, anonymous "report wrong data"), list view, open-data
CSV/GeoJSON; staff workspace with a grouped, collapsible left sidebar and count badges; facility form with map picker and live check;
one coordinate rule set for form and CSV (decimal comma, DMS refused, inside regency and chosen kecamatan, swapped lat/lng, precision,
duplicates by name 100 m / category 30 m); CSV import preview → apply as drafts; draft → publish/return → deactivate/activate with
race-safe tokens; citizen report handling; sensitive categories hidden from the public; work map; categories, kecamatan, accounts,
log, Tampilan Situs. Fictional "Kabupaten Contoh" drawn over a rural area of the basemap.
Remaining: own tile server for heavier traffic; polygon editing for kecamatan (out of scope for the demo).

## 08–10
See `ROADMAP.md`. Not started.
