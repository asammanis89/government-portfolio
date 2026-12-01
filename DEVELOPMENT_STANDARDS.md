# Development Standards

Stack (decided 2026-11-27): **TypeScript on Spacefast** — see `PORTFOLIO_MASTER.md` §5.
Reference implementation of every rule below: `projects/01-simpeg-lite`.

## Environment
- Node ≥ 22.5 (built-in `node:sqlite`), npm. Spacefast CLI via `npx spacefast …` (no global install needed).
- Optional MySQL parity tests: isolated MariaDB from XAMPP in `.tools/mariadb-test` (port 3307), see project README.
- `.tools/php84` (portable PHP 8.4) exists from the initial audit but is not used by the TypeScript projects.

## Project layout (per app)
```
index.html, app/*.html      pages (Vite multi-page app)
src/shared/                 constants + zod schemas used by API and browser
src/server/                 Hono app, auth, db (adapters, migrations, seed), routes, services
src/worker.ts               Spacefast Functions entry → built to dist/functions/api/[...rest].js
src/client/                 lib (api, html templating, layout, exporters) + pages + styles
tests/                      Vitest API tests
public/_headers             security headers for static pages
docs/                       PRODUCT_SPEC, ARCHITECTURE, DATABASE_DESIGN, API_DOCUMENTATION, DESIGN_SYSTEM,
                            USER_GUIDE, TEST_REPORT, SECURITY_REVIEW, DEPLOYMENT
```

## Backend rules
- Every route: input validated with a shared zod schema; 422 with per-field messages on failure.
- Role checks on the server (`requireRole`) plus record-level checks; never rely on hidden buttons.
- SQL: parameterised only; identifiers only from fixed maps; LIKE with `ESCAPE '!'` (portable MySQL/SQLite).
- Schema changes only via versioned migrations (`src/server/db/migrations.ts`), rendered per dialect; never edit an applied migration.
- Foreign keys with explicit ON DELETE; indexes for every filter/sort column.
- Multi-statement writes that must succeed together use `atomic()` (`db.batch`, one transaction).
- Unique-constraint errors mapped to 409 with a field message (match both SQLite column and MySQL constraint names).
- Audit log for every create/update/delete/login/export/upload/download; never store passwords or file bytes.
- Unknown errors → generic 500; details only in server logs.

## Frontend rules
- Render HTML only through the escaping `html` tagged template (`src/client/lib/dom.ts`).
- No inline scripts (CSP `script-src 'self'`).
- Required states: loading (skeleton / disabled button with spinner), empty, error (field + toast), success (toast).
- Accessibility: labelled inputs, `aria-invalid`/`aria-describedby` on errors, skip link, visible focus, charts mirrored as tables.
- Responsive: check 375 px, 768 px, ≥ 1280 px. Tables use `.table-stack` on phones.
- Each app gets its own visual identity (palette, typography) documented in `docs/DESIGN_SYSTEM.md`; contrast ratios computed, not guessed.

### Design process (mandatory from 2026-11-27, after user feedback that apps 01–03 looked like one template)
1. Before writing any page, collect Pinterest references and generate the key screens in Google Stitch (see "Design source" below).
   Apps 01–04 used the `ui-ux-pro-max` skill here; from app 05 the user dropped it (2026-11-30): **Pinterest + Stitch only**.
2. Pick a **shell that no earlier app uses** and record it in the table below. Change typeface, palette, radius and layout concept,
   not just colours.
3. Main navigation lists only tasks the audience performs; developer material (API docs) goes in the footer or on the relevant page.
4. Run the `vectorlab-ux-skills:anti-slop` checklist before release: no gradient heroes/CTAs, no glass, no cartoon illustrations,
   no decorative icon circles or pastel pills on static text, icons in inputs only when functional. Grep
   `radial-gradient|conic-gradient|backdrop-filter|rounded-pill|999px` must be empty.
5. Record the direction, tokens with computed contrast and the anti-slop result in `docs/DESIGN_SYSTEM.md`.

Update 2026-11-28: the user rejected the editorial/minimal look and chose directions from Pinterest references. The anti-slop grep in
step 4 is relaxed for these apps (soft gradients, photo banners and coloured stat tiles are the chosen style); keep contrast ≥ 4.5:1 for text.

| App | Concept (Pinterest reference) | Shell | Type | Palette (Pinterest) |
|---|---|---|---|---|
| 01 SIMPEG Lite | dark HR dashboard, photo banner, colour tiles | dark sidebar with icons | Plus Jakarta Sans | saffron `#E0A526` on neutral charcoal; light variant |
| 02 LaporWarga | civic portal, photo hero card, service tiles | navy public header + navy staff task bar | Manrope | "Emerald Green" `#081C2D/#1F7A63/#F5F7FA`; dark variant |
| 03 SatuData Daerah | bright data portal, photo banner, pastel KPI cards | blue pill navigation bar (public + staff) | Poppins + Inter | "Inter" blue `#2563EB/#0F172A/#F7F8FC`; dark variant |
| 04 ArsipDigital | archive register, photo sign-in | narrow left icon rail + top bar | Source Serif 4 + Source Sans 3 | **two colours only**: forest green `#1F4D3A` + kraft cream `#D8C39A`, rest neutral |
| 05 DesaHub | village letter service, Stitch direction C "Kantor Desa Rapi" (user: "more maroon") | green top bar + green page band; bottom tab bar on phones; master–detail request list | Lexend + Public Sans | **green only** (user, 2026-12-01; was maroon): leaf green `#2D6A3E` + sage `#8FA98B`, rest neutral |
| 06 RencanaKita | regional portal pattern (Stitch direction G "Portal Berornamen", after 3 rounds; user: A–F "too template") | floating white navbar over a teal ornament band; panels with vertical labels; top sheet menu on phones | Figtree | **two colours only**: teal `#0F5C57` + gold `#D9A441`, rest neutral |
| 07 GeoPelayanan | facility map, Stitch direction A "Peta Lapangan" (of 3) | full-screen map with floating panel + detail drawer; workspace with olive **left sidebar** (grouped, badges, collapsible) | Public Sans + IBM Plex Mono | **two colours only**: burnt orange `#D9622B` (buttons `#B9501F`) + deep olive `#3F4A2A`, rest neutral |
| 08–10 | choose new (Pinterest + Stitch) | must differ | must differ | **two colours only** + neutrals (user rule from 04) |

Colour rule (user, 2026-11-28): no "AI look" — dark mode uses neutral charcoal (`#121212` page, `#1c1c1c` cards, `#262626` raised),
no navy/blue-purple tinted darks, no purple/indigo/violet gradients or coloured glows, no cyan-on-navy accents.

### Design source: Pinterest + Google Stitch only (user decision 2026-11-30; `ui-ux-pro-max` no longer used)
Stitch is reached through its MCP server (`claude mcp add stitch --transport http https://stitch.googleapis.com/mcp
--header "X-Goog-Api-Key: …" -s user`, key created by the user in Stitch settings and never committed). The UI/UX step is:
1. Pinterest references → 2. generate the key screens in Stitch (sign-in, dashboard, main list, detail, mobile) with a prompt that
   states our rules: **two colours only** + neutrals, neutral charcoal dark mode, no purple/indigo/cyan "AI look", no glows,
   Indonesian copy, synthetic data, demo disclaimer → 3. pick one direction with the user → 4. translate the chosen screens into our
   stack (Vite + Bootstrap 5.3 + shared modules); Stitch HTML/Tailwind output is a visual reference, not code to paste.
If Stitch is not connected, do research, spec and Pinterest references first, and hold the design step until the user connects
Stitch (no fallback design skill).

### Layout and copy (user decisions 2026-12-01, from app 07)
- Workspace (admin/staff) navigation is a **left sidebar**, not a top bar: grouped menu, one icon per item, count badges, collapsible
  to an icon rail, a drawer from the left on phones.
- **Little text on screen:** short titles and key numbers; icons, chips, maps and charts instead of explanatory paragraphs; details
  behind tooltips, drawers or "Tentang" pages. Disclaimers stay one line.

### Mandatory for every app (from 2026-11-28)
- Light/dark switch: `public/theme-init.js` in `<head>` + `src/client/lib/theme.ts` (storage key `theme`, event `themechange`).
- Motion: `src/client/lib/motion.ts` (GSAP + ScrollTrigger: headline word reveal, card reveal, row stagger, count-up, photo parallax,
  ripple) + CSS (page view transitions, modal/toast/progress/shake). Everything off under `prefers-reduced-motion`.
- Admin "Tampilan Situs" page backed by `src/client/lib/site-overrides.ts` (browser-only storage, see SECURITY_STANDARDS).
- Plain language: no developer jargon in the main UI; API material sits behind "Untuk pengembang aplikasi". Copy passes `humanizer-id`.
- Work is split by the brief's roles (CTO/PM, UI/UX, Architect, Frontend, Backend, Data, QA, Security, DevOps, Docs).

## Quality gates (must pass before TESTING → SECURITY_REVIEW)
```bash
npm run typecheck && npm test && npm run build && npm audit
TEST_MYSQL_URL=mysql://root:<pw>@127.0.0.1:3307/<db>_test npm test   # MySQL parity
```
Plus manual browser checks recorded in `docs/TEST_REPORT.md`. Never record a result that was not produced by a run.

## Browser testing etiquette
The built-in browser pane may hold the user's own sign-in tabs. Open app tests in a dedicated tab and never run scripts or
navigate in a tab whose origin is not the app under test.

## Git
- One repository per project; the master folder ignores `projects/*/node_modules`, `dist`, `.data`, `.tools`.
- Conventional messages (`feat:`, `fix:`, `docs:`, `test:`, `chore:`). Public repos under `github.com/asammanis89/` (user approved 2026-11-27).
- Never commit `.env*`, `.setup-token`, `.data/`, `dist/`, `node_modules/`, `~/.spacefast/auth.json`.
