# Security & Privacy Standards

## Public-sector portfolio safety
- Every app shows a visible **"Demo portofolio — bukan sistem resmi pemerintah. Data sintetis."** banner
  (layout header or footer) and states the same in README.
- No official logos, coats of arms (Garuda), ministry names or domains that imply endorsement.
- No claims of integration with SIASN, BKN, SP4N-LAPOR!, Satu Data Indonesia, SRIKANDI, SAKIP, Dukcapil, etc.
- No real personal data. Identifiers that resemble official formats are generated and **marked fake**:
  - Employee ID: `DEMO-` prefix + 10 digits (not the 18-digit NIP format).
  - Citizen ID (where needed): `DEMO-` prefix + random digits, never a valid NIK structure.
- Collect only fields the workflow needs. No religion, ethnicity, health or family data unless the workflow strictly requires it.

## Authentication
- Session auth with hashed passwords (bcrypt, Laravel default). Login throttled (5 attempts/minute per email+IP).
- Session regenerated on login; invalidated on logout.
- Demo credentials are documented, use `password` style throwaway values, and are seeded only when `APP_ENV != production` **or** `DEMO_MODE=true`.
- No public self-registration for internal systems.

## Authorization
- Every route behind `auth` except public pages. Role checks via Gates/Policies on the server; hiding a button is not authorization.
- Least privilege: employee/demo accounts see only their own records.
- Tests must cover denied access for each role.

## Input & output
- All input validated with Form Requests (types, lengths, enums, `exists:` for foreign keys).
- Eloquent / query builder bindings only — no string-concatenated SQL.
- Blade `{{ }}` escaping; `{!! !!}` forbidden for user content.
- CSRF token on every state-changing form (Laravel default). State changes never via GET.
- Mass assignment guarded with explicit `$fillable`.

## File uploads
- Whitelist MIME + extension (e.g. `pdf,jpg,jpeg,png`), max size (e.g. 2 MB), validated server-side.
- Store on the **private** disk (`storage/app/private`), outside the web root; serve through an authorised controller download.
- Generated random filenames; original name kept only as metadata.

## Secrets & config
- `.env` never committed; `.env.example` contains placeholders only.
- `APP_DEBUG=false` and `APP_ENV=production` in deployed environments.
- No API keys or tokens in code, docs, screenshots or commit history.

## Logging & audit
- Activity log for create/update/delete of core records: who, what, when, IP. Logs never store passwords or file contents.

## Review checklist (per project, recorded in `docs/SECURITY_REVIEW.md`)
Auth, authorization matrix, validation, SQL injection, XSS, CSRF, uploads, secrets exposure,
sensitive data inventory, dependency audit (`composer audit`, `npm audit`), security headers, debug mode.
