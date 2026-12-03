# School management software (French UI)

Web application to manage several schools owned by one promoteur. Phase 1 is the **finance module**. Academic modules (grades, bulletins, visits) come later.

## Stack
- Django + PostgreSQL, server-rendered templates + HTMX. No separate JS frontend.
- Python `Decimal` for all money. Never `float`.
- UI language: French. Code, comments, model names: English.
- Tests with pytest + pytest-django. Every finance rule and every permission rule needs a test.

## Structure
Promoteur -> School -> Section -> Class
- Schools: CS La Lune (codes: CSLL), Les Héritiers d’Afrique (LHA), ITEM (ITEM).
- Sections: La Lune = maternelle, primaire, secondaire; Héritiers = primaire, secondaire; ITEM = one section (option Sciences, 1ère to 4ème).
- The students, fees, payments and expenses all belong to a **section**.
- Section currency is a setting (USD or CDF). Héritiers primaire is CDF.

### Levels, options and classes
- **Level** (niveau): per section, ordered. Maternelle and primaire have their own levels. Secondaire: 7ème EB, 8ème EB, then 1ère to 4ème.
- **Option** (filière): optional, per section, only for the levels that use it. All options and levels are data created by the owner, never hardcoded.
- **Class** = section + level + option (nullable) + division (nullable, e.g. A, B, C) + school year. Display name is built from these, e.g. "1ère Électronique" or "3ème Construction B".
- La Lune secondaire: 7ème EB and 8ème EB (no option), then 1ère to 4ème in five options: Électronique, Électricité, Construction, Commerciale et Gestion, Techniques Sociales.
- Héritiers secondaire: 7ème EB and 8ème EB, then options Nutrition, Techniques Agricoles, Vétérinaire (sample files use the codes NUT, TA, VET). Which levels each option covers is set by the owner (sample files only show 1ère to 3ème).
- ITEM: a single option, Sciences, 1ère to 4ème. ITEM starts at 1ère (no 7ème/8ème EB).
- Fees are defined per section + level + option, so two options in the same level can cost different amounts.
- A student is enrolled in one class per school year (Enrollment). Moving to the next year, or choosing an option after 8ème EB, creates a new enrollment. The student record and matricule never change.
- Later academic modules (subjects, bulletins) also depend on the option, so keep option as a first-class table.

## Roles (permissions stored in the database, enforced on the server)
- Promoteur: sees everything in all schools; combined dashboard with a school/section filter.
- Financier: finance module only, only for the sections assigned to them.
- Proviseur, préfet, direction, titulaire, enseignant: **no access to finance**. (Their academic screens come in later phases.)
- Hiding a menu item is not security. Every view and every query must be filtered by the user’s assigned sections, and each rule must have a test.

## Finance rules (do not break)
1. A payment is stored in the currency actually received, with the exchange rate used and the amount converted to the section currency.
2. Balance = fee due − sum of valid payments. It is always computed, never typed by hand.
3. Payments and expenses are **never deleted**. They are cancelled with a mandatory reason, stay in the history, and are excluded from totals.
4. Every create, cancel, fee change and unlock writes to an audit log (who, when, what, before/after).
5. Per-student fee adjustments (discount, exemption) need a reason.
6. USD and CDF are never added together. Totals are per section and per currency.
7. Receipts have a unique number per school, printable.
8. Expense categories: teacher payments, transport, school supplies, plus categories the owner can add.

## Student identity
- Matricule format: `{SCHOOLCODE}-{YEAR}-{5-digit sequence}`, e.g. `CSLL-2026-00001`.
- Sequence per school and per year. The matricule belongs to the student for life (enrollment changes each year), is never reused, never edited.
- Parent portal (later phase): matricule + PIN (stored hashed), with attempt limits. Grades hidden when fees are unpaid according to a per-section setting, with an unlock exception (reason + optional expiry).

## Settings, not hardcoded
Currencies per section, school year, fee types, fee components, the "paid enough" rule, bulletin weights and pass marks.

## Data
- Files in `/sample_data` are demo data, not the source of truth. Load them only through a seed command that can be wiped in one step and marks every record as demo.
- Real student lists are imported through an upload tool with a preview and an error list (missing names, duplicates, missing fees). Nothing is saved until the owner confirms.
- Design for the import from the start: every student and payment record has a `source` (manual, import, demo) and an optional `import_batch` reference. A batch can be reviewed and rolled back as a whole. The import maps the file’s class names (e.g. "1NUT", "1ère Électronique") to existing Class records, and lets the user map any that are not recognized. Imported past payments have no date and are marked as imported.
- Until the upload tool exists, students are created one by one with the student form.

## Design (must look clean, calm and professional)
The owner will judge the software by how it looks. Build a small design system once, then reuse it everywhere.
- Tailwind CSS (standalone CLI, no Node build chain if possible) + HTMX. Reusable template partials/components: button, input, select, card, table, badge, modal, toast, empty state, page header.
- Layout: left sidebar (school/section switcher at the top, then navigation), slim top bar with user menu, content area with a max width. On phones the sidebar becomes a drawer. Every screen must work on a phone.
- Palette (CSS variables): ink #14213D, primary deep teal #0F5F73 (hover #0B4B5C), primary tint #DFF0F4, background #F4F6F8, surface #FFFFFF, border #DDE3EA, muted text #5D6B82; success #1B7A43, warning #9A5B00, danger #B3261E, each with a soft tint. Dark mode can come later, so use variables only, no hardcoded colors.
- Type: Inter, self-hosted (no external font service, internet can be weak). Money and numbers use tabular figures and are right-aligned in tables. One clear type scale, generous spacing, base 15 to 16 px.
- Style: white cards on a light gray background, 1px borders, one corner radius (8px), no heavy shadows, no gradients, no decorative illustrations. Status is shown with small badges (Soldé, Partiel, Impayé, Annulé).
- Writing: French, sentence case, plain verbs on buttons ("Enregistrer le paiement", not "Submit"). Error messages say what went wrong and how to fix it. Empty tables say what to do next.
- Accessibility and performance: visible keyboard focus, sufficient contrast, labels on every field, light pages (no large images or heavy JS), print stylesheet for receipts.
- Reference: the clickable finance demo (demo_finance.html) is the visual target for dashboard, payment form, receipt and tables.

## Working agreements
- Build one phase at a time, small commits, run the tests before saying a task is done.
- Before touching finance calculations or permissions, write the tests first.
- Ask before adding a new dependency or changing the data model of existing tables; use migrations.
- Show a short plan before large changes.

## Phases
0. Setup (project, Postgres, French locale, login, design system and app shell, backups)
1. Core (schools, sections, classes, school year, users and roles, audit log, student form and matricule)
2. Finance MVP (fee types, adjustments, payments, receipts, balances, unpaid list, expenses, dashboards per section, promoteur view)
3. Import tool and one-school pilot
4. Parent portal
5. Academic (grades, bulletins, automatic proclamation)
6. Direction tools (class visits, préfet, primary and maternelle views)
7. Rollout to the other schools
