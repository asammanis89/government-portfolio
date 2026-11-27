# Project Registry

Statuses: PLANNED · RESEARCHING · DESIGNING · DEVELOPMENT · TESTING · SECURITY_REVIEW · READY_FOR_DEPLOYMENT · DEPLOYING · DEPLOYED · BLOCKED

| # | Name | Status | Stack | Progress | Tests | Security review | Deployment | Public URL | Repository | Last update |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | SIMPEG Lite | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Chart.js, Spacefast Functions + DB | All core features implemented, docs complete, SVG logo (v7) | 45/45 (SQLite) · 42/42 API (MariaDB 10.4) · browser + live checks | Done 2026-11-27 (3 findings fixed) | Spacefast v7, verified 2026-11-27 | https://simpeg-lite-demo.space.fast/ | Local only (`projects/01-simpeg-lite`, no git yet) | 2026-11-27 |
| 02 | LaporWarga | DEPLOYED | TypeScript, Hono, Vite, Bootstrap 5.3, Chart.js, Spacefast Functions + DB | All core features implemented, docs complete | 37/37 (SQLite) · 36/36 (MariaDB, before last test) · browser + live checks | Done 2026-11-27 | Spacefast v1+env, verified 2026-11-27 | https://laporwarga-demo.space.fast/ | Local only (`projects/02-laporwarga`) | 2026-11-27 |
| 03 | SatuData Daerah | PLANNED | TypeScript on Spacefast (+ Python for offline data prep, if useful) | 0% | — | — | — | — | — | 2026-11-27 |
| 04 | ArsipDigital | PLANNED | TypeScript on Spacefast | 0% | — | — | — | — | — | 2026-11-27 |
| 05 | DesaHub | PLANNED | TypeScript on Spacefast | 0% | — | — | — | — | — | 2026-11-27 |
| 06 | RencanaKita | PLANNED | TypeScript on Spacefast | 0% | — | — | — | — | — | 2026-11-27 |
| 07 | GeoPelayanan | PLANNED | TypeScript on Spacefast + Leaflet | 0% | — | — | — | — | — | 2026-11-27 |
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
2. Initialise git and push to GitHub (needs the user's go-ahead and a GitHub remote; `gh` CLI not installed).
3. Optional later: Excel import, scheduled demo reset via Spacefast cron.

## 02 — LaporWarga
Features: guest/anonymous/citizen submission with evidence, ticket + one-time tracking code, public tracking, public statistics,
verification/assignment/reject workflow, officer handling with internal notes vs public responses, citizen follow-ups, SLA/overdue,
Excel export, role dashboards, categories/districts, accounts, self-registration, audit log, demo reset.
Remaining: git/GitHub (user go-ahead); optional email notifications.

## 03–10
See `ROADMAP.md`. Not started.
