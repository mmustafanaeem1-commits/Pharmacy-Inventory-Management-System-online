"""Production entry point:  gunicorn wsgi:app --bind 0.0.0.0:$PORT --workers 1 --threads 4

Environment variables (see .env.example): SECRET_KEY (required), DATA_DIR, ADMIN_PASSWORD, CASHIER_PASSWORD,
PUBLIC_BASE_URL, DEMO_DATA, COOKIE_SECURE, RAAST_IBAN.
"""
import logging
import os

from werkzeug.middleware.proxy_fix import ProxyFix

import config
from app import create_app
from app.extensions import db
from app.migrate import init_database
from app.models import User
from app.security import validate_password
from app.seed import seed_all

log = logging.getLogger("pharmacare")

if not config.DATABASE_URL:
    os.makedirs(config.DATA_DIR, exist_ok=True)
secret = os.environ.get("SECRET_KEY", "")
if len(secret) < 24 or secret == "dev-only-change-me":
    raise RuntimeError("Set the SECRET_KEY environment variable to a long random value "
                       "(python -c \"import secrets; print(secrets.token_hex(32))\").")

app = create_app("config.ProductionConfig")
# The platform's proxy terminates HTTPS: trust its X-Forwarded-* headers so links, QR codes and cookies use https.
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

# Vercel: cold starts must be fast, so tables/seed run only when AUTO_INIT=1 (scripts/init_db.py does it once).
if os.environ.get("AUTO_INIT", "1") == "1":
    init_database(app)                         # creates tables / adds new columns, never deletes data
    with app.app_context():
        seed_all(with_demo_sales=os.environ.get("DEMO_DATA", "1") == "1")   # idempotent
        # Replace the demo passwords from the environment, but only while an account still has its demo password,
        # so a password the user chose later is never overwritten on restart.
        for username, env_name in (("mustafa", "ADMIN_PASSWORD"), ("alizeh", "CASHIER_PASSWORD")):
            new = os.environ.get(env_name)
            user = User.query.filter_by(username=username).first()
            if user and new and user.check_password(username):
                problem = validate_password(new, username)
                if problem:
                    raise RuntimeError(f"{env_name}: {problem}")
                user.set_password(new)
                user.must_change_password = False
                db.session.commit()
        for username in ("mustafa", "alizeh"):
            user = User.query.filter_by(username=username).first()
            if user and user.check_password(username):
                log.warning("SECURITY: account '%s' still uses its DEMO password. Set ADMIN_PASSWORD / CASHIER_PASSWORD.", username)
