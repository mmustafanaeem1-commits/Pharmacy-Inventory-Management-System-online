"""Vercel entry point: exposes the Flask app from backend/wsgi.py."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND = os.path.join(ROOT, "backend")
sys.path.insert(0, BACKEND)
os.environ.setdefault("AUTO_INIT", "0")      # the database is prepared once by scripts/init_db.py, not on every cold start

from wsgi import app  # noqa: E402,F401
