# Animation, theme switch and copy pass — design (approved 2026-11-28)

## Intent
The user wants the three live apps (01 SIMPEG Lite, 02 LaporWarga, 03 SatuData Daerah) to feel modern: good-looking animation on
every feature, a light/dark theme switch "like standard websites", and natural Indonesian UI copy. Visual direction was already
chosen from Pinterest references (SIMPEG navy dark, SatuData light banner dashboard, LaporWarga navy portal).

## Goals
- Animation from a real library on page load, scroll, stats, charts, cards, tables, modals, toasts and theme change.
- Theme switch (sun/moon) in every header; first visit follows `prefers-color-scheme`, choice saved in `localStorage`.
- Each app gets the missing variant (SIMPEG light, SatuData dark, LaporWarga dark); charts recolour on switch.
- UI copy rewritten with the `humanizer-id` skill.

## Non-goals / anti-goals
- No CDN scripts (CSP `script-src 'self'`), no new UI framework, no motion when the user asks for reduced motion.
- Animation must not hide content if JS fails (elements start visible; GSAP animates *from* hidden).

## Approaches
| Option | Trade-off | Decision |
|---|---|---|
| GSAP 3 + ScrollTrigger (npm, bundled) | ~25 KB gz; presets exist in the user's `ui-ux-pro-max` skill; strong stagger/scroll/counter | **Picked** (user approved) |
| Motion (motion.dev) | smaller, no presets in the user's skills | not picked |
| AOS | scroll fade only | too limited |

## Design
- Per app, two small files (same code in each repo, `ponytail` rule: no shared package):
  - `public/theme-init.js` — classic script in `<head>` that sets `data-bs-theme` before paint (no flash, CSP-safe).
  - `src/client/lib/theme.ts` — toggle button, persistence, `themechange` event; View Transitions API crossfade when supported.
  - `src/client/lib/motion.ts` — GSAP: `revealPage()` (hero/header fade-up, cards stagger with ScrollTrigger),
    `countUp()` for numbers, `staggerRows()` for tables after load/filter; hover lift via CSS transitions;
    modals/toasts via CSS keyframes. Respects `prefers-reduced-motion`.
- Mount points: `mountApp` / `mountPublic` call `initTheme()` + `revealPage()`; pages call `staggerRows()` after rendering lists;
  Chart.js keeps its built-in grow animation and re-reads colours on `themechange`.
- Order: finish LaporWarga redesign → theme + motion in 3 apps → copy pass → test, browser QA (light/dark, 1366/375), publish, push.

## Left to the builder
Exact easing/durations (use skill GSAP "Subtle/Standard" presets), dark/light token values (contrast ≥ 4.5:1 for text).
