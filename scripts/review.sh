#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
bash scripts/assets.sh
export SCHOOL_DEV=1 SCHOOL_SQLITE=1
python manage.py migrate
if ! python manage.py shell -c 'from django.contrib.auth import get_user_model; raise SystemExit(int(not get_user_model().objects.filter(is_active=True).exists()))'; then
  python manage.py createsuperuser
fi
pytest -q
python manage.py runserver
