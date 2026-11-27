# Research — Project 01 SIMPEG Lite (2026-11-27)

## Business problem
Government HR units (Bagian Kepegawaian / BKPSDM) keep employee master data, position history,
education, training and supporting documents. In smaller units this often lives in scattered
spreadsheets and paper folders, which makes it slow to answer basic questions ("how many staff per unit?",
"who retires next year?", "where is the appointment decree for X?") and leaves no record of who changed what.

National platforms exist (e.g. BKN's SIASN) — SIMPEG Lite does **not** imitate or integrate with them.
It models a small, self-contained unit-level employee information system.

## Users
| Role | Need |
|---|---|
| Administrator | Manage accounts, master data (units, positions), see audit trail |
| HR operator (operator kepegawaian) | Maintain employee records and histories, upload documents, export reports |
| Employee (pegawai) | View own record and documents, change own password |

## Core workflow
1. Admin sets up units (unit kerja) and positions (jabatan).
2. HR operator registers an employee (fake ID `DEMO-##########`) with unit, position, rank, employment type.
3. Career changes are recorded as **position history**; recording a new current position closes the previous
   one and updates the employee's current unit/position in one transaction.
4. Education and training records and supporting documents are attached.
5. HR searches/filters and exports lists (Excel, PDF) and individual profiles (PDF).
6. Every change is written to the activity log.

## Libraries evaluated (Packagist API, 2026-11-27)
| Package | Version | License | Requirement | Decision |
|---|---|---|---|---|
| laravel/laravel | 13.11.0 | MIT | PHP ^8.3 | **Use** |
| maatwebsite/excel | 4.0.7 (2026-11-17) | MIT | PHP ^8.3, Laravel 12/13 | **Use** for Excel export |
| barryvdh/laravel-dompdf | 3.1.2 (2026-02-21) | MIT | PHP ^8.1, Laravel 9–13 | **Use** for PDF |
| spatie/laravel-activitylog | 5.1.5 (2026-11-13) | MIT | **PHP ^8.4** | Not used — would force PHP 8.4 hosting; a 1-table audit log is small |
| spatie/laravel-permission | 8.5.1 (2026-11-26) | MIT | PHP ^8.3 | Not used — 3 fixed roles fit a `role` column + Policies |
| bootstrap / bootstrap-icons | 5.3 / 1.x (npm) | MIT | — | **Use** |
| chart.js | 4.x (npm) | MIT | — | **Use** for statistics |
| @fontsource/plus-jakarta-sans | npm | OFL-1.1 | — | **Use** — self-hosted font, no Google Fonts request |

All maintained (releases in 2026). Exact installed versions are recorded in the project's
`OPEN_SOURCE_ATTRIBUTIONS.md` from `composer.lock` / `package-lock.json`.

## Open-source alternatives looked at
GitHub has many "SIMPEG" Laravel repositories (mostly Indonesian student/agency projects, often
unlicensed or without tests). None is copied: licensing is unclear and the goal is to demonstrate own design.
Ideas taken at concept level only: tabbed employee profile, history sub-records, unit-based statistics.
