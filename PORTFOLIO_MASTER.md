# Government Workflow Portfolio — Master Document

> **Disclaimer.** All applications in this portfolio are **independent portfolio demonstrations**.
> They are not official government systems, are not endorsed by any government institution,
> and are not integrated with any official platform (e.g. SIASN, SP4N-LAPOR!, Satu Data Indonesia,
> SRIKANDI, SAKIP). All personal data is **synthetic**.

## 1. Purpose

Ten functional web applications inspired by Indonesian public-sector workflows (HR administration,
complaint handling, open data, archives, village services, planning, facility maps, assets, queues,
performance). The portfolio demonstrates practical engineering for IT roles in public institutions:
web development, database design, data processing (CSV/Excel), APIs, UI/UX, testing, security and
documentation.

## 2. Principles

1. **Functional, not mockups.** Every button, form and CRUD operation must persist and be tested.
2. **Honest.** No fabricated test results, users, partnerships or deployments. Simulated data is labelled.
3. **Completeness over quantity.** One finished project beats three half-finished ones.
4. **Independent projects.** Each app lives in `projects/NN-name/`, has its own repository, docs and deploy path.
5. **Synthetic data only.** No real NIK, NIP, citizen or employee records. See `SECURITY_STANDARDS.md`.

## 3. Repository layout

```
government-portfolio/
  PORTFOLIO_MASTER.md        this file — vision, principles, environment audit
  PROJECT_REGISTRY.md        status table for all 10 projects
  ROADMAP.md                 phases and milestones
  PROGRESS_LOG.md            dated log of work done (resume point)
  DEVELOPMENT_STANDARDS.md   coding, git, testing, UI standards
  SECURITY_STANDARDS.md      security + privacy rules for every project
  DEPLOYMENT_TRACKER.md      hosting research and per-project deployment state
  docs/                      shared research notes
  projects/
    01-simpeg-lite/ ... 10-kinerjaku/
```

## 4. Environment audit (2026-11-27)

| Item | Finding | Impact |
|---|---|---|
| OS | Windows 10 Pro 19045, Git Bash + PowerShell | Commands written for both shells |
| Workspace | Started in a temporary session folder; moved to `D:\government-portfolio` (long temp path broke Composer extraction) | Permanent location |
| PHP (system) | 8.0.30 from XAMPP (`C:\xampp\php`), no `intl` | Too old for Laravel 12/13 (needs 8.2/8.3+) |
| PHP (portable) | **8.4.28 NTS x64** downloaded from `downloads.php.net` (SHA256 verified) into `.tools/php84` | Prepared for Laravel; **not used** after the switch to TypeScript. XAMPP untouched |
| Composer | 2.7.6 (`C:\composer`) | Not needed for the TypeScript stack |
| Node / npm | 22.19.0 / 10.9.3 | Vite asset builds OK |
| Python | 3.12.6 | Available for data processing (Project 03) |
| Databases | XAMPP MariaDB 10.4.32 binaries; Node 22 built-in `node:sqlite` | SQLite for dev/tests; isolated MariaDB instance (`.tools/mariadb-test`, port 3307) for MySQL parity tests |
| Docker | 29.8.0 CLI installed, daemon **not running** | Not used; optional later |
| Git | 2.55, global identity configured | Local repos only — no push without user approval |
| GitHub CLI | **not installed** | Repository creation/push must be done by the user or after `gh` install + login |
| Web research | Available (web search + page fetch) | Library/hosting research is real, sources cited |
| Browser | Built-in browser pane available | Used for UI/responsive testing |
| Hosting account | User has a **Spacefast** team (Automattic); CLI `spacefast` 0.10.0 via `npx` | Static + JS Functions + Zero (MySQL); **no PHP runtime** → all apps in TypeScript |
| Disk | ~19 GB free on C: | Enough |

## 5. Stack decision (revised 2026-11-27)

**Decision by the user:** all apps are built in **TypeScript and hosted on Spacefast**, because Spacefast offers free
hosting on the user's existing team. Spacefast does not run PHP/Laravel (see `docs/RESEARCH_SPACEFAST_PLATFORM.md`),
so the original Laravel plan was replaced. Earlier Laravel research is kept in `docs/RESEARCH_01_SIMPEG_LITE.md` for reference.

| Layer | Choice | Why |
|---|---|---|
| Hosting | Spacefast Space: static CDN + Functions worker (`functions/api/[...rest].js`) | Free plan, HTTPS, one database per Space |
| API | Hono (TypeScript) + zod validation | Web-standard, runs on Spacefast, Node and in tests (no lock-in) |
| Frontend | Vite multi-page app + TypeScript + Bootstrap 5.3 + Bootstrap Icons | Builds on the user's HTML/CSS/JS/Bootstrap skills |
| Charts | Chart.js 4 | MIT, simple |
| Database | Space DB through `env.DB` (D1 API, MySQL per docs); SQLite (`node:sqlite`) locally; MariaDB for parity tests | One SQL codebase, dialect-aware migrations |
| Auth | Own session auth (PBKDF2, hashed session tokens, HttpOnly cookies) | Spacefast built-in auth is private beta |
| Authorization | Role column + server-side role middleware + record-level checks | 3 fixed roles per app |
| Excel / PDF | write-excel-file / jsPDF + autotable, generated in the browser | Small worker bundle, no worker CPU pressure |
| Files | DB-stored (≤ 2 MB) | No storage binding for workers on Spacefast |
| Tests | Vitest API tests (SQLite + MariaDB), manual browser checks | |

Projects may deviate when justified (e.g. Leaflet for Project 07, Python scripts for offline data preparation in Project 03).
