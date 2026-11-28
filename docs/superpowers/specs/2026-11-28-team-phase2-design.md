# Phase 2 for apps 01–03: team split, admin "Tampilan Situs", fuller motion, palette fix (design, 2026-11-28)

Source of the team model: the original brief (graphify graph, community "Team Roles & Project Docs": 10 roles, 9 phases,
Phase 7 multi-role review board).

## Why
The user wants (1) work organised like a real web team, (2) plain language instead of API jargon, (3) theme switch on every site,
(4) "complete and many" animations, (5) colours re-picked from Pinterest references, (6) admins able to change front-end images,
with demo edits kept **only in that visitor's browser**, as on https://asammanis89.github.io/desain-web/ (its admin login says changes
are saved in the browser only).

## Non-goals / anti-goals
- No server-side image storage for the demo: a public demo account must never change what other visitors see.
- No SVG uploads (script risk), no CDN, no inline scripts (CSP).

## Approaches for "admin changes images"
| Option | Trade-off | Decision |
|---|---|---|
| Browser-only overrides (IndexedDB blob + localStorage text) | zero abuse risk, no backend change, works offline; resets per browser | **Picked** (matches user's reference site) |
| Server storage visible to everyone | real CMS, but a public demo admin could deface the homepage | rejected for demo |
| Server storage scoped to the session | safe, but more backend and lost on logout | not needed |

## Design
- `src/client/lib/site-overrides.ts` per app: `getOverrides()`, `saveImage(slot, File)` (JPEG/PNG/WebP ≤ 2 MB, checked by MIME + magic bytes),
  `saveText(key, value)`, `resetOverrides()`, `applyOverrides()` (sets CSS var `--hero-image: url(blob:…)` and replaces texts marked
  `data-editable="key"`). Storage key prefix per app (`simpeg:`, `laporwarga:`, `satudata:`).
- Admin page **"Tampilan Situs"** (admin role only, in the existing workspace nav): image dropzone with live preview, headline/subheadline
  fields, "Kembalikan ke bawaan", and the notice "Perubahan hanya tersimpan di browser ini". Public/home pages call `applyOverrides()`.
- Slots: SIMPEG `banner` (dashboard + sign-in), LaporWarga `hero` (home), SatuData `banner` (home).
- Motion additions (GSAP + CSS): cross-page View Transitions (`@view-transition { navigation: auto; }`), hero photo parallax (ScrollTrigger scrub),
  headline word reveal, button ripple, nav-indicator slide, chart grow, form-error shake, success check pop, image-preview fade; all off
  under reduced motion.
- Palette (Pinterest): LaporWarga "Emerald Green" (#081C2D/#1F7A63/#F5F7FA/#9AA3A8), SatuData "Inter" blue (#2563EB/#0F172A/#F7F8FC/#64748B),
  SIMPEG "Indigo Night" (#4338CA/#6366F1/#A5B4FC) on dark navy; light/dark both checked ≥ 4.5:1.
- Copy: API wording moved behind "Untuk pengembang aplikasi"; humanizer-id on UI text.

## Team split (who does what)
| Brief role | Work |
|---|---|
| CTO / PM | this spec, registry/progress updates, scope control |
| UI/UX Designer | palettes, "Tampilan Situs" layout, motion list |
| Software Architect | `site-overrides.ts` contract, storage keys, CSP fit |
| Frontend Engineers ×3 | one per app, in parallel (separate repos) |
| QA Engineer | browser QA light/dark × 1366/375, admin flow, reduced motion |
| Security Engineer | upload checks, no SVG, storage scope, demo notice |
| DevOps | build, publish 3 Spaces, verify live |
| Docs | DESIGN_SYSTEM, USER_GUIDE ("ganti gambar"), attributions (GSAP, Unsplash, fonts), PROGRESS_LOG |
