# Roadmap

Rule: finish one project end-to-end (spec → build → test → security review → docs → deployment prep)
before starting the next. Order follows the master brief.

## Phase 1 — Foundation projects
| # | Project | Focus | Target state |
|---|---|---|---|
| 01 | SIMPEG Lite | Employee records, RBAC, Excel/PDF export, audit log | **DEPLOYED 2026-11-27** — https://simpeg-lite-demo.space.fast/ |
| 02 | LaporWarga | Public complaints, ticketing, assignment, analytics | **DEPLOYED 2026-11-27** — https://laporwarga-demo.space.fast/ |
| 03 | SatuData Daerah | Dataset catalog, CSV/Excel validation (Python), approval, API | **DEPLOYED 2026-11-27** — https://satudata-daerah-demo.space.fast/ |

## Phase 2 — Administration projects
| # | Project | Focus |
|---|---|---|
| 04 | ArsipDigital | Archive classification, versioning, loan simulation |
| 05 | DesaHub | Village service requests, letter numbering, PDF letters — **DEPLOYED 2026-11-30** — https://desahub-demo.space.fast/ |
| 06 | RencanaKita | Programs/activities, indicators, simulated budget, reports — **DEPLOYED 2026-11-30** — https://rencanakita-demo.space.fast/ |

## Phase 3 — Operations projects
| # | Project | Focus |
|---|---|---|
| 07 | GeoPelayanan | Leaflet map, facility CSV import, coordinate validation — **DEPLOYED 2026-12-01** — https://geopelayanan-demo.space.fast/ |
| 08 | AsetKu | Assets, QR codes, loans/transfers, Excel import/export |
| 09 | AntrianPintar | Queue issuing/calling, counter display, wait-time simulation |
| 10 | KinerjaKu | Performance indicators, realization, verification, reports |

## Stack note
All projects: TypeScript on Spacefast (user decision 2026-11-27). Reuse the SIMPEG Lite skeleton (auth, RBAC, audit log,
D1 adapters, migrations, test helpers, layout) — copy and adapt per app; each app keeps its own visual identity.

## Phase 4 — Portfolio website
Separate site with its own identity (profile, project catalog, case studies, CV, contact form, CMS).
Starts only after several projects are complete. Candidate host: the user's Spacefast team
(static/JS hosting) — CMS/contact form needs a backend, to be decided then.

## Per-project milestone checklist
1. Research (problem, users, workflow, libraries, licenses)
2. Product spec (features, user stories, acceptance criteria)
3. Design system (palette, typography, components)
4. Architecture + database design + API contract
5. Implementation in modules: foundation → DB → auth → core → admin → frontend → reports
6. Tests (feature tests, permission tests, validation tests) + manual browser checks incl. mobile
7. Security review
8. Documentation set (README, ARCHITECTURE, DATABASE_DESIGN, API_DOCUMENTATION, USER_GUIDE, TEST_REPORT, SECURITY_REVIEW, DEPLOYMENT, OPEN_SOURCE_ATTRIBUTIONS)
9. Deployment (only marked DEPLOYED after the URL is verified)
