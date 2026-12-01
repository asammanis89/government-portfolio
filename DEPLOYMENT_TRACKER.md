# Deployment Tracker

> A project is **DEPLOYED** only after its public URL was opened and critical routes were verified.
> Free tiers change often — every note below records the date it was checked and its source quality.

## Hosting research (checked 2026-11-27)

### Spacefast (user already has a team: "Ardha's Team") — CHOSEN for all apps (user decision 2026-11-27)
Verified in production: `env.DB` runs MySQL DDL, `batch()` is transactional, **max 256 bound parameters per statement**,
DATE/DATETIME returned as ISO strings, clean URLs, platform analytics script injected into pages.

Source: official docs — spacefast.com/setup.md, /docs/functions, /docs/pricing, /docs/limits, /docs/cli, /docs/git.
- Runtimes documented: static sites, JS/TS Functions (worker), "Zero" runtime with one MySQL DB per Space.
- **No documented PHP or Laravel runtime, no Composer build step.** (setup.md mentions "PHP functions" once, no docs page describes it — unresolved; `/docs/wordpress/` not yet read.)
- Personal plan $0: 20 Spaces, 1 GB disk per Space, 100 CI minutes/month; object storage max 5 MiB per file.
- Auth: `sf login` (browser) or API key `sfa_...` via `SPACEFAST_TOKEN`. Deploy: `sf publish ./dist` or git push.
- **Verdict:** good fit for the static **portfolio website** (Phase 4) and static project landing pages.
  Not usable for the Laravel apps unless Spacefast confirms PHP support.

### Laravel-capable candidates (not yet verified first-hand)
Source quality: third-party blog comparisons (codeless.co, websiteplanet.com, stackpicker.dev, granite.so,
hostreviewarea.com, codingcush.com, vpswala.org, googiehost.com) — partly SEO content, details conflict.

| Host | Claimed free offer | Concerns |
|---|---|---|
| InfinityFree | PHP + MySQL, free subdomain + SSL | No SSH/cron, daily hit limit, short execution time → must upload `vendor/` and run migrations via a one-off route or import SQL |
| Render | Free web service (Docker), sleeps after 15 min idle | Free tier has no persistent disk → uploads lost on redeploy; needs external MySQL/Postgres |
| Railway | Small monthly credit | Credit amount disputed; may require card |
| Fly.io | Reportedly no free tier for new orgs since 2024 | Requires card |
| Paid VPS / shared hosting (Niagahoster/Hostinger/etc.) | Full PHP 8.3+, MySQL, SSH | Costs money — needs user approval |

**Recommendation (pending user decision):** prepare every Laravel project for two targets:
1. **Shared hosting style** (InfinityFree or any cPanel host): `composer install --no-dev` locally, upload, point docroot to `public/`.
2. **Docker** (Render or any container host): `Dockerfile` with PHP-FPM/`php artisan serve`, SQLite or external MySQL.

Spending money or creating hosting accounts requires the user's explicit approval.

## Per-project deployment state

| # | Project | Target | Status | Public URL | Verified on |
|---|---|---|---|---|---|
| 01 | SIMPEG Lite | Spacefast Space `simpeg-lite-demo` (team `ardha-team`) | DEPLOYED (v12: Pinterest redesign, neutral dark, theme/motion, Tampilan Situs, overflow dropdowns) | https://simpeg-lite-demo.space.fast/ | 2026-11-27 (API + browser checklist in project `docs/DEPLOYMENT.md`; v8 redesign: home + health checked live) |
| 02 | LaporWarga | Spacefast Space `laporwarga-demo` (team `ardha-team`) | DEPLOYED (v8: Pinterest redesign, neutral dark, theme/motion, Tampilan Situs, overflow dropdowns) | https://laporwarga-demo.space.fast/ | 2026-11-27 (project `docs/DEPLOYMENT.md`; v5 redesign: home + health checked live) |
| 03 | SatuData Daerah | Spacefast Space `satudata-daerah-demo` (team `ardha-team`) | DEPLOYED (v10: Pinterest redesign, neutral dark, theme/motion, Tampilan Situs, overflow dropdowns) | https://satudata-daerah-demo.space.fast/ | 2026-11-27 (project `docs/TEST_REPORT.md` → live checks; v6 redesign: home, catalogue, footer API link checked live) |
| 04 | ArsipDigital | Spacefast Space `arsipdigital-demo` (team `ardha-team`) | DEPLOYED (v1 + env SETUP_TOKEN/DEMO_MODE/DB_DIALECT, seeded) | https://arsipdigital-demo.space.fast/ | 2026-11-28 (health, seed, staff/admin access, download, reports, CSP checked live) |
| 05 | DesaHub | Spacefast Space `desahub-demo` (team `ardha-team`) | DEPLOYED (v1 + env SETUP_TOKEN/DEMO_MODE/DB_DIALECT, seeded) | https://desahub-demo.space.fast/ | 2026-11-30 (26 live checks incl. sign flow on MySQL, then re-seeded; project `docs/DEPLOYMENT.md`) |
| 06 | RencanaKita | Spacefast Space `rencanakita-demo` (team `ardha-team`) | DEPLOYED (v1 + env SETUP_TOKEN/DEMO_MODE/DB_DIALECT, seeded) | https://rencanakita-demo.space.fast/ | 2026-11-30 (30 live checks incl. return → fix → verify on MySQL, then re-seeded; project `docs/DEPLOYMENT.md`) |
| 07 | GeoPelayanan | Spacefast Space `geopelayanan-demo` (team `ardha-team`) | DEPLOYED (v5 + env SETUP_TOKEN/DEMO_MODE/DB_DIALECT, seeded) | https://geopelayanan-demo.space.fast/ | 2026-12-01 (31 live checks incl. publish race and CSV import on MySQL, then re-seeded; project `docs/DEPLOYMENT.md`) |
| 08–10 | — | — | Not started | — | — |
