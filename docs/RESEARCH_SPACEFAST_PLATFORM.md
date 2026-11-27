# Research — Spacefast as the portfolio hosting platform (2026-11-27)

Source: official docs, read as Markdown from `https://spacefast.com/docs/llms-full.txt` and the
per-page `.md` files (functions, database, storage, frameworks, limits, cli, config-file). CLI tested: `spacefast` 0.10.0 via `npx`.

## Decision (user, 2026-11-27)
The user chose **TypeScript on Spacefast** for all 10 apps because Spacefast has a free plan and the user already
has a team there. Laravel/PHP is **not** runnable on Spacefast (no documented PHP runtime, no Composer build).

## What Spacefast offers (relevant facts)
| Capability | Detail | Consequence for our apps |
|---|---|---|
| Static hosting | Any folder; Vite is a detected framework (`vite build` → `dist`) | Frontend = Vite + TypeScript + Bootstrap |
| Functions runtime | Worker (Cloudflare-Workers-style isolate). Layouts: root `handler.ts` (whole Space), `functions/` file router (only its own routes; everything else stays static), or OpenNext | API lives under `functions/api/...`; static pages served by CDN |
| Handler shape | Standard `Request`/`Response`; `context = { params, env, ctx }` | Use Hono (portable Web-standard router) inside one catch-all route |
| Database | `env.DB` with the **D1 API** (`prepare().bind().all()/first()/run()`), reaching the Space's own DB through a broker. Docs say a Space's DB is MySQL | Exact SQL dialect verified with a probe deploy (see below) |
| Migrations | Platform migrations apply only to the Zero runtime. Functions workers manage their own tables | We ship our own versioned SQL migrations + runner |
| Object storage | 5 MiB per file; upload paths = Zero client SDK, REST API (needs API token), CLI. **No worker binding documented** | Uploaded documents stored in the DB (size-capped), not in Storage |
| Local dev | `sf dev` does **not** run Functions (`runtime_dev_unsupported`) | Run the same Hono app locally on Node with a D1-compatible adapter |
| Bundle limit | Compiled worker bundle 24 MiB, 256 routes/version | Keep server deps small; heavy work (Excel/PDF) in the browser |
| Node built-ins | Changelog: "Run CommonJS Node built-ins in Functions bundles" | Prefer Web Crypto anyway (portable) |
| Built-in auth | "Private Beta, for small or internal apps" | Not relied on. Own session auth with demo accounts |
| Free plan | $0 "Personal": 20 Spaces, 1 GB disk per Space (files + DB), 100 CI build minutes/month | 10 apps + portfolio fit in 20 Spaces; keep seed data and uploads small |
| Auth for CLI | `sf login` (device flow) or `sfa_…` API key; on Windows the token is stored in plaintext `~/.spacefast/auth.json` | Never commit or print it |

## Alternatives considered
- **Zero runtime** (Spacefast's own TS framework, MySQL, live queries, schema-as-code). Rejected for now:
  only 5 field types (`string`, `number`, `boolean`, `userId`, `id`), no SQL aggregation, proprietary API
  (portfolio would not show transferable SQL skills), auth tied to the beta built-in auth.
- **Laravel elsewhere** (Render/InfinityFree). Rejected by the user in favour of free Spacefast hosting.
