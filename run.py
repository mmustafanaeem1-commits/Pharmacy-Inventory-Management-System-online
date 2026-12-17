from app import create_app
from app.migrate import init_database
from app.seed import seed_all

app = create_app()

init_database(app)   # creates missing tables + adds new columns to an older database (never deletes data)
with app.app_context():
    seed_all(with_demo_sales=True)   # idempotent: does not duplicate or reset anything

if __name__ == "__main__":
    # 0.0.0.0 = reachable from phones on the same Wi-Fi (receipt QR codes). Debug mode stays OFF because its
    # debugger would be exposed to the whole network; set FLASK_DEBUG=1 only when developing on this PC alone.
    import os
    debug = os.environ.get("FLASK_DEBUG") == "1"
    if not debug:
        from app.sales import lan_ip
        print(f"\n  Phones on the same Wi-Fi can open: http://{lan_ip()}:5000\n")
    app.run(host="127.0.0.1" if debug else "0.0.0.0", port=5000, debug=debug)
