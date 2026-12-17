"""Run ONCE from your own PC after creating the Supabase project (and again after updating the code).

    set DATABASE_URL=postgresql://...   (Supabase connection string)
    set SECRET_KEY=any-long-random-text
    set ADMIN_PASSWORD=...  set CASHIER_PASSWORD=...  set DEMO_DATA=0
    python scripts/init_db.py

Creates all tables, roles, branches and the two first accounts in Supabase. Safe to repeat: it never deletes data.
"""
import os
import sys

BACKEND = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "backend")
sys.path.insert(0, BACKEND)
os.chdir(BACKEND)
os.environ["AUTO_INIT"] = "1"
if not os.environ.get("DATABASE_URL"):
    sys.exit("Set DATABASE_URL first (Supabase > Project Settings > Database > Connection string).")

import wsgi  # noqa: E402,F401  (importing it runs the setup)
from app.extensions import db  # noqa: E402
from sqlalchemy import inspect  # noqa: E402

with wsgi.app.app_context():
    tables = inspect(db.engine).get_table_names()
print(f"Done. {len(tables)} tables in the database.")
