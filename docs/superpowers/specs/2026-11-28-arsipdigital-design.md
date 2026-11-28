# Project 04 ArsipDigital — design (2026-11-28, awaiting approval)

Brief (original brief, project 04): document uploads, archive classification, metadata, search, filters, archive codes,
document history, access control, versioning, archive loan simulation, reports, dashboard. Roles: Administrator, Archivist, Staff.
Internal records system for a fictional regional office ("Kabupaten Contoh"); synthetic data only; no claim of following or
integrating any official archive system (classification scheme is our own simplified demo scheme).

## Visual
- **Two colours only** (user rule, from project 04): forest green `#1F4D3A` (primary: buttons, active menu, headings accents, charts)
  + kraft cream `#D8C39A` (accent: archive-code labels, highlights, second chart series). Everything else neutral
  (white `#FFFFFF`, paper `#F6F5F1`, greys, charcoal `#121212/#1C1C1C/#262626` in dark mode). No other hues, no gradients between hues.
  Status = neutral pill + icon/text, not colour-coded rainbow. Charts use green, cream, and greys only.
- Shell (must differ from 01 sidebar, 02 task bar, 03 pill bar): **narrow left icon rail** (icons + small labels) + top bar with search,
  theme switch and user. Sign-in page: split with archive-shelf photo (Unsplash) + form.
- Mandatory modules copied from app 03: `theme-init.js`/`theme.ts` (light/dark), `motion.ts` (GSAP), `site-overrides.ts` +
  admin "Tampilan Situs" (sign-in photo + texts, browser-only). Plain Indonesian copy (humanizer-id).

## Data model
- `units` (fictional work units), `classifications` (code like `KP.01`, name, retention active/inactive years, default access level).
- `archives`: archive code (auto `{class}/{unit}/{year}/{seq}`), title, description, unit, classification, document date, physical
  location (room/shelf/box), access level `biasa|terbatas|rahasia`, status `aktif|inaktif|usul_musnah`, current version.
- `archive_versions`: file (PDF/JPG/PNG ≤ 2 MB, base64 in DB, type checked by magic bytes), version no, change note, uploader.
- `archive_events`: history (created, metadata changed, new version, status changed, loaned, returned, downloaded).
- `loans`: archive, borrower, purpose, requested/approved/due/returned dates, status `diajukan|disetujui|ditolak|dipinjam|dikembalikan`,
  overdue computed; one open loan per archive.
- `users` (admin/archivist/staff, staff tied to a unit), sessions, login attempts, activity log — same as other apps.

## Access control
- Admin: everything. Archivist: all archives, classifications, approve/return loans, change status.
- Staff: list/search archives of **own unit** (biasa + terbatas) and `biasa` of other units (metadata only); `rahasia` hidden;
  file download only for own-unit archives or an approved active loan; can request loans and upload archives for own unit.
  Every file download is logged.

## Pages
Dasbor (counts, per-classification chart, loans due, recent activity) · Arsip (search + filters: kata kunci, klasifikasi, unit, tahun,
akses, status; table with code) · Detail arsip (metadata, file preview/download, versions, history, loan button) · Form arsip ·
Unggah versi · Peminjaman (my requests / approvals, return, overdue) · Klasifikasi & Unit (master) · Laporan (by classification/unit/
year, loans, overdue; Excel + PDF export) · Akun · Log aktivitas · Tampilan Situs.

## Team split
CTO/PM spec + registry · UI/UX palette/shell · Architect schema + API contract (zod in `src/shared`) · Backend engineer (routes,
access rules, tests incl. MariaDB parity) · Frontend engineers (pages) · QA (browser light/dark, 1366/375) · Security (access matrix,
upload checks) · DevOps (Spacefast `arsipdigital-demo`, seed) · Docs (README, spec, architecture, DB, API, user guide, test report,
security review, deployment, attributions).

## Approaches
| Option | Trade-off | Decision |
|---|---|---|
| Copy app 03 skeleton (Hono + D1-style DB + Vite MPA, theme/motion/overrides) | fastest, proven on Spacefast | **Picked** |
| Copy app 01 (SIMPEG) skeleton | has document upload code, but older shell/modules | reuse its upload/PDF code only |
