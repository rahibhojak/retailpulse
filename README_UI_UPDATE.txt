RETAILPULSE - PRODUCTION CONFIGURATION PATCH

FILES IN THIS PATCH
- config/settings.py: environment-driven settings; safe production defaults; HTTPS cookies/redirect/HSTS; WhiteNoise static files; PostgreSQL via DATABASE_URL with SQLite fallback locally.
- requirements.txt: adds WhiteNoise, PostgreSQL URL/driver support, and Gunicorn.
- Procfile: production web-server start command for common Linux hosts.
- .env.example: example local environment values (not loaded automatically).
- .gitignore: excludes secrets, virtual environments, local SQLite database, and collected static files from Git.

APPLY
1. Back up your current RetailPulse folder.
2. Copy this patch's config/settings.py over RetailPulse/config/settings.py.
3. Copy requirements.txt over RetailPulse/requirements.txt.
4. Copy Procfile and .gitignore into the same folder as manage.py.
5. Do NOT replace db.sqlite3. Keep your existing database and user accounts.
6. In the activated Windows venv, run:
   pip install -r requirements.txt
   $env:DEBUG="True"
   python manage.py check
   python manage.py runserver

IMPORTANT
- DEBUG defaults to False. For local development, set $env:DEBUG="True" in the terminal before running Django.
- Production must set DJANGO_SECRET_KEY, ALLOWED_HOSTS, CSRF_TRUSTED_ORIGINS, and DATABASE_URL in the hosting provider's environment settings.
- Use a managed PostgreSQL database in production. SQLite is only the local fallback.
- Set ALLOWED_HOSTS to the deployed hostname only (no https://), e.g. retailpulse.example.com.
- Set CSRF_TRUSTED_ORIGINS to full origins including scheme, e.g. https://retailpulse.example.com.
- Do not upload .env, db.sqlite3, or credentials to GitHub.
- Before going live, create a fresh production superuser and migrate the production database. Do not rely on local users or the local SQLite database being present on the host.
- After deploying, run: python manage.py migrate && python manage.py collectstatic --noinput
