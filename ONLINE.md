# PharmaCare: Vercel + Supabase deployment

Website = Vercel (Flask app), database = Supabase (Postgres). Total 4 steps.

## 1. Supabase (database)
1. supabase.com > New project. Region: closest to Pakistan (Singapore / Mumbai). Save the database password.
2. Click **Connect** > **Transaction pooler** > copy the string (port 6543). Replace `[YOUR-PASSWORD]` with your password.
   This is your `DATABASE_URL`.

## 2. Create the tables (once, from your PC)
Windows (Command Prompt, inside this project folder):
```
set DATABASE_URL=postgresql://postgres.xxxx:PASSWORD@aws-0-xx.pooler.supabase.com:6543/postgres
set SECRET_KEY=any-long-random-text-24-or-more-characters
set ADMIN_PASSWORD=YourAdminPass123
set CASHIER_PASSWORD=YourCashierPass123
set DEMO_DATA=0
pip install -r requirements.txt
python scripts/init_db.py
```
It prints `Done. 23 tables in the database.` Use `DEMO_DATA=1` instead if you only want a demo with sample medicines.
Passwords: 8+ characters, letters and numbers, must not equal the username.

## 3. Vercel (website)
1. Push this folder to a private GitHub repository (GitHub Desktop: Commit, then Publish repository).
2. vercel.com > Add New > Project > import the repository. Framework: Other. Do not change the build settings.
3. Environment Variables (see `.env.example`): `SECRET_KEY` (same as step 2), `DATABASE_URL`, `AUTO_INIT=0`,
   `COOKIE_SECURE=1`, `PHARMACY_NAME`, `RAAST_IBAN` (YOUR account), `PUBLIC_BASE_URL` (fill after first deploy).
4. Deploy. Open `https://YOUR-PROJECT.vercel.app`.

## 4. Cashier access
Send the cashier the website link + username/password. Admin can add more cashiers in **User Management**
(assign the branch). Cashier logs in and lands on Sales & Billing. Add the site to the phone/PC home screen or bookmarks.

## Notes
- Updating the code later: push to GitHub, Vercel redeploys by itself. If the update adds database columns, run
  `python scripts/init_db.py` again (never deletes data).
- Backups: Supabase dashboard > Database > Backups (daily on the Pro plan; on the free plan run `pg_dump` yourself
  regularly). The in-app Backup download works only with the local SQLite version.
- Free Supabase projects pause after 1 week of no use. For a real pharmacy use the paid plan.
- Local use at the shop still works: `start.bat` (SQLite), nothing changed there.
