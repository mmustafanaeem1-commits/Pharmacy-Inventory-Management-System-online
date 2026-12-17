"""Database helper commands.

    python manage.py init     create tables + seed (safe to repeat)
    python manage.py reset    DELETE the database and rebuild it with demo data
    python manage.py verify   print tables, row counts and check the login accounts
"""
import os
import sys

from sqlalchemy import inspect

from app import create_app
from app.extensions import db
from app.models import User
from app.migrate import init_database
from app.seed import seed_all


def init_db(app):
    added = init_database(app)
    if added:
        print("Database upgraded, new columns:", ", ".join(added))
    with app.app_context():
        return seed_all(with_demo_sales=True)


def verify(app):
    with app.app_context():
        insp = inspect(db.engine)
        print("Tables:")
        for t in sorted(insp.get_table_names()):
            count = db.session.execute(db.text(f'SELECT COUNT(*) FROM "{t}"')).scalar()
            print(f"  {t:<20} {count:>4} rows")
        print("\nLogin accounts:")
        for username, pw in (("mustafa", "mustafa"), ("alizeh", "alizeh")):
            u = User.query.filter_by(username=username).first()
            ok = bool(u and u.check_password(pw))
            bad = bool(u and u.check_password("wrong-password"))
            print(f"  {username}: role={u.role.name if u else None}, correct password accepted={ok}, "
                  f"wrong password rejected={not bad}, hash starts with '{u.password_hash[:7] if u else ''}'")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "init"
    app = create_app()
    if cmd == "reset":
        path = os.path.join(app.config["SQLALCHEMY_DATABASE_URI"].replace("sqlite:///", "", 1))
        if os.path.exists(path):
            os.remove(path)
    if cmd in ("init", "reset"):
        print(init_db(app))
    elif cmd == "verify":
        init_db(app)
        verify(app)
    else:
        print(__doc__)
