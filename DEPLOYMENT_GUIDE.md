# RetailPulse — Deployment Guide (Planned Render Deployment)

> **Status:** Preparation guide only. RetailPulse has not yet been deployed to Render. Follow this checklist closer to the college demonstration date.

## 1. Before starting

- Confirm the latest tested code is pushed to GitHub `main`.
- Check Render's current pricing, plan limits, and database retention/expiry rules.
- Choose a PostgreSQL plan that remains available through the demonstration.
- Use the same region for the web service and database where practical.
- Back up any data that must be retained. Local `db.sqlite3` is not automatically migrated to PostgreSQL.

Render plan names, pricing, free-tier availability, expiry rules, and dashboard labels can change. Check current Render documentation before creating resources.

## 2. Create PostgreSQL

1. In the Render dashboard, create a PostgreSQL database.
2. Give it a name such as `retailpulse-db`.
3. Select a region and a plan suitable for the required retention period.
4. Wait until the database is available.
5. Copy the internal database connection URL for a web service in the same Render region, if provided.

Treat the database URL as a password. Never paste it into chat or commit it to GitHub.

## 3. Create the web service

1. Create a new Web Service.
2. Connect GitHub and select `rahibhojak/retailpulse`.
3. Select branch `main`.
4. Choose the Python runtime and repository root.
5. Build command:

```bash
pip install -r requirements.txt
```

6. Start command:

```bash
gunicorn config.wsgi:application
```

The repository also contains a Procfile with this Gunicorn WSGI command.

## 4. Configure environment variables

Set these in the Render web service environment settings. Do not put real values in GitHub.

| Variable | Production value |
|---|---|
| `DEBUG` | `False` |
| `DJANGO_SECRET_KEY` | A newly generated, long, random secret |
| `ALLOWED_HOSTS` | Actual assigned hostname only, without `https://` |
| `CSRF_TRUSTED_ORIGINS` | Full HTTPS origin, e.g. `https://your-service.onrender.com` |
| `DATABASE_URL` | PostgreSQL connection URL supplied by Render |

Use the actual hostname assigned to the service. Do not assume the example hostname is available.

## 5. HTTPS and HSTS

The current settings enable SSL redirect, secure cookies, and HSTS when `DEBUG=False`. HSTS is configured for a long duration. Before production launch:
- Confirm the platform terminates HTTPS and forwards the protocol header correctly.
- Confirm the service works over HTTPS.
- Confirm `SECURE_PROXY_SSL_HEADER` matches the host's proxy behavior.
- Confirm `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` are correct.
- Run `python manage.py check --deploy` in the configured production environment.

Do not enable long-lived HSTS on a domain until HTTPS is working reliably.

## 6. Initialize the production database

After deployment, use the host's supported shell/console and run:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

Confirm the current Render workflow before deciding where migrations and static collection should run.

Create fresh production user accounts. Local SQLite users and records do not automatically transfer to PostgreSQL.

## 7. Live verification

Test the deployed HTTPS URL:
- Login and logout.
- Manager and Staff access restrictions.
- Product create/edit/list operations.
- Sale creation and stock deduction.
- Low-stock alerts.
- Analytics and exports.
- Django Admin access for authorized staff.
- Data persistence after restart/redeploy.
- Static assets and responsive layout.

Do not use real customer or sensitive business data in a college demonstration unless the application has been reviewed for that use.

## 8. Backups and retention

Before the demonstration:
- Confirm the database plan will not expire before the required date.
- Confirm backup/export options and retention limits.
- Keep a separate backup of demonstration data.
- Never assume a free database or free web service remains available indefinitely.

## 9. Troubleshooting

| Symptom | Check |
|---|---|
| Application fails to start | Render logs, build output, Gunicorn command, dependency installation |
| DisallowedHost | `ALLOWED_HOSTS` contains the assigned hostname |
| CSRF verification failed | `CSRF_TRUSTED_ORIGINS` contains the full HTTPS origin |
| Database connection error | `DATABASE_URL`, database availability, region/network |
| Missing CSS or images | `collectstatic`, WhiteNoise middleware, static storage |
| Login/session issues | HTTPS proxy configuration and secure cookie settings |
| Empty database | Run migrations and create production users; local SQLite is separate |

## 10. After the demonstration

Decide whether to keep the service online. Review current hosting/database costs, backup needs, and whether the portfolio needs a continuously available live demo. Otherwise preserve the GitHub repository, screenshots, and a sanitized demo dataset so the project can be redeployed later.
