import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


# Where the SQLite file lives. On a live server set DATA_DIR to a PERSISTENT disk/volume, otherwise the data is lost on every redeploy.
DATA_DIR = os.environ.get("DATA_DIR") or os.path.join(BASE_DIR, "instance")


def _database_url():
    """Supabase/Postgres when DATABASE_URL is set, otherwise the local SQLite file."""
    url = os.environ.get("DATABASE_URL", "").strip()
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            url = "postgresql+psycopg2://" + url[len(prefix):]     # pin the driver we install (psycopg2-binary)
    return url


def _engine_options(url):
    if not url.startswith("postgresql"):
        return {}
    from sqlalchemy.pool import NullPool
    # Serverless (Vercel): every invocation opens a short connection through Supabase's pooler; do not keep a pool.
    opts = {"poolclass": NullPool}
    if "localhost" not in url and "127.0.0.1" not in url:
        opts["connect_args"] = {"sslmode": "require"}
    return opts


DATABASE_URL = _database_url()


class Config:
    # Set a real SECRET_KEY in the environment before any real deployment.
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL or ("sqlite:///" + os.path.join(DATA_DIR, "pharmacy.db"))
    SQLALCHEMY_ENGINE_OPTIONS = _engine_options(DATABASE_URL)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    MAX_FAILED_LOGINS = 5
    LOCKOUT_MINUTES = 15
    INACTIVITY_TIMEOUT_MINUTES = 20
    # Demo accounts have weak passwords. Set True to force a password change at first login.
    ENFORCE_FIRST_LOGIN_PASSWORD_CHANGE = False
    PHARMACY_NAME = "PharmaCare Pharmacy"
    PHARMACY_ADDRESS = "Lahore, Pakistan (demo)"
    TAX_RATE_PERCENT = 0            # sales tax added at checkout
    TIMEZONE_OFFSET_HOURS = 5       # Pakistan = UTC+5 (times are stored in UTC)
    PUBLIC_BASE_URL = ""            # e.g. http://192.168.1.10:5000 so QR codes work from phones on your Wi-Fi
    # Online payment by QR (Raast): customer scans, amount is already filled in. JazzCash wallet IBAN.
    RAAST_IBAN = os.environ.get("RAAST_IBAN", "PK71JCMA1508923280094559")
    RAAST_BANK_NAME = "JazzCash"
    RAAST_ACCOUNT_LABEL = "JazzCash 0328 0094559"
    RAAST_QR_MINUTES = 15           # how long a bill's payment QR stays valid
    API_TOKEN_HOURS = 8             # how long a REST API token stays valid
    LEAD_TIME_DAYS = 3              # supplier delivery time used for reorder dates
    COVER_DAYS = 30                 # days of stock the reorder suggestion aims to cover


class ProductionConfig(Config):
    """Live server. Everything secret comes from environment variables (see .env.example), never from the code."""
    SECRET_KEY = os.environ.get("SECRET_KEY")                       # REQUIRED: wsgi.py refuses to start without it
    SESSION_COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "1") == "1"   # set COOKIE_SECURE=0 only if you serve plain http
    ENFORCE_FIRST_LOGIN_PASSWORD_CHANGE = True
    PUBLIC_BASE_URL = os.environ.get("PUBLIC_BASE_URL", "").rstrip("/")
    PHARMACY_NAME = os.environ.get("PHARMACY_NAME", Config.PHARMACY_NAME)
    PHARMACY_ADDRESS = os.environ.get("PHARMACY_ADDRESS", Config.PHARMACY_ADDRESS)


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite://"  # in-memory
    SQLALCHEMY_ENGINE_OPTIONS = {}
