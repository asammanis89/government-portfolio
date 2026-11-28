# Animation + Theme Switch Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans (Native, chosen by the user: "Setuju, kerjakan"). Steps use `- [ ]`.

**Goal:** GSAP animation on every feature, a light/dark switch and humanised copy in apps 01–03.
**Architecture:** per app `public/theme-init.js` (pre-paint), `src/client/lib/theme.ts`, `src/client/lib/motion.ts`; shells call them.
**Tech Stack:** TypeScript, Vite MPA, Bootstrap 5.3 colour modes, GSAP 3 + ScrollTrigger (npm), Chart.js.
**Spec:** `docs/superpowers/specs/2026-11-28-animation-theme-design.md`

## Global Constraints
- CSP `script-src 'self'`: no CDN, no inline scripts/handlers; `theme-init.js` served from `public/`.
- `prefers-reduced-motion: reduce` → no GSAP motion, final state shown.
- Content visible without JS; GSAP only uses `from()` tweens.
- Storage key `theme` with values `light` | `dark`; attribute `data-bs-theme` on `<html>`; event `themechange` on `document`.
- Text contrast ≥ 4.5:1 in both themes.

## Review Focus
1. Theme flashes on load → `theme-init.js` in `<head>` before CSS.
2. `localStorage` blocked (privacy mode) → falls back to system, no exception.
3. Charts keep old colours after switch → charts listen to `themechange` and update.
4. Lists re-rendered by filters animate every time but never stay hidden → `staggerRows()` uses `from()` + `clearProps`.
5. Reduced motion users still get count-up jumps → `countUp()` sets final text immediately.

---

### Task 1: Finish LaporWarga navy portal
- [ ] Browser QA of home, lapor, lacak, statistik, masuk, staff dashboard at 1366 and 375 px; fix issues.

### Task 2: Theme core (all 3 apps)
**Files:** create `public/theme-init.js`, `src/client/lib/theme.ts`, `tests/theme.test.ts`; modify every `*.html` / `app/*.html` (generator or sed) to load `/theme-init.js` in `<head>`.
**Produces:** `resolveTheme(stored: string | null, prefersDark: boolean): 'light' | 'dark'`, `initTheme(): void`, `themeToggleButton(): Html`, `currentTheme(): 'light' | 'dark'`.
- [ ] Test `resolveTheme`: (`'dark'`, false) → `'dark'`; (`'light'`, true) → `'light'`; (null, true) → `'dark'`; (`'x'`, false) → `'light'`.
- [ ] Implement; toggle uses `document.startViewTransition` when available.

### Task 3: Motion core (all 3 apps)
**Files:** create `src/client/lib/motion.ts`; `npm i gsap`.
**Produces:** `revealPage(root?: ParentNode): void` (header/hero fade-up 0.5 s power2.out; `.card, .kpi, .stat-card, .service-tile, .topic-tile, .dataset-card, .step-card` scroll reveal y 16, stagger 0.06, start 'top 90%'), `countUp(el: HTMLElement, to: number, format?: (n: number) => string): void` (1.2 s power1.out), `staggerRows(container: ParentNode): void` (rows/cards y 8, 0.3 s, stagger 0.03).
- [ ] CSS: hover lift on cards/buttons, modal/toast keyframes, `@media (prefers-reduced-motion)` off.

### Task 4: Wire + theme variants
- [ ] `mountApp`/`mountPublic` add toggle + call `initTheme()`, `revealPage()`.
- [ ] Stats call `countUp`; list pages call `staggerRows` after render; charts recolour on `themechange`.
- [ ] CSS variants: SIMPEG `[data-bs-theme=light]`, SatuData/LaporWarga `[data-bs-theme=dark]`.

### Task 5: Copy pass
- [ ] Apply `humanizer-id` to hero/headline/body/empty-state copy in generators and page scripts.

### Task 6: Verify + ship
- [ ] `npm run typecheck && npm test && npm run build` per app; browser QA light/dark × 1366/375; publish; push; update DESIGN_SYSTEM, attributions (GSAP license, photos), PROGRESS_LOG.
