# Gestion scolaire

French Django app shell. Run `bash scripts/review.sh` with Python 3.10+ and curl on Linux, macOS or WSL. On first run choose your local review account. Open http://127.0.0.1:8000/ and visit **Aperçu des composants**. The review command uses a local SQLite database. For PostgreSQL, set SCHOOL_DEV=1, leave SCHOOL_SQLITE unset, configure PGDATABASE, PGUSER, PGPASSWORD and PGHOST, then run migrations and create a user.

The asset script downloads the standalone Tailwind CLI and HTMX once per setup and serves browser assets locally. Edit assets/design.css and templates/ui, then rerun bash scripts/assets.sh. The checked-in stylesheet provides baseline styling before compilation. The preview contains fictional rows. The disabled section selector is a placeholder.

Review at 360px and desktop widths. Check keyboard focus, Escape in dialogs, French login errors, sign-out, the four badges, numeric alignment, notification and print preview.
