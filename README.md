# RetailPulse

**A Smart Inventory and Sales Management System built with Python and Django.**

RetailPulse is a web application for managing product inventory and sales operations. It brings together product records, stock quantities, sales processing, stock monitoring, role-based access, and analytics.

> **Project status:** The local application and GitHub source repository are set up. Public deployment is intentionally planned closer to the college demonstration so temporary hosting resources are not consumed early.

## Features

- Dashboard for key inventory and sales information.
- Product management, including name, SKU, category, description, price, quantity, and reorder level.
- Sales recording with stock deduction in the sales workflow.
- Low-stock monitoring based on product reorder levels.
- Analytics views for inventory and sales information.
- Manager and Staff role-based access.
- Django administration with staff/superuser permissions.

## Technology stack

| Layer | Technology |
|---|---|
| Backend | Python, Django |
| Local database | SQLite |
| Planned production database | PostgreSQL |
| Frontend | Django templates, HTML, CSS, JavaScript |
| Production static files | WhiteNoise |
| Production server | Gunicorn |
| Version control | Git, GitHub |

## Project structure

```text
RetailPulse/
├── config/                 # Django configuration, URLs, WSGI/ASGI
├── inventory/              # Inventory application
├── sales/                  # Sales application
├── static/                 # Static assets
├── templates/              # Shared Django templates
├── .env.example            # Example environment variables (no real secrets)
├── .gitignore
├── Procfile
├── manage.py
├── requirements.txt
├── README.md
├── PROJECT_DOCUMENTATION.md
└── DEPLOYMENT_GUIDE.md
```

## Run locally (Windows PowerShell)

### 1. Clone the repository

```powershell
git clone https://github.com/rahibhojak/retailpulse.git
cd retailpulse
```

### 2. Create and activate a virtual environment

```powershell
py -m venv venv
.env\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this for the current terminal session and retry:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.env\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Enable local development mode

The project settings default `DEBUG` to `False`. For local development, set it in the current PowerShell session:

```powershell
$env:DEBUG="True"
```

The settings file has a development-only fallback key when `DEBUG=True`. The current settings read operating-system environment variables; they do **not** automatically load `.env` files.

### 5. Apply migrations and create an admin user

```powershell
python manage.py migrate
python manage.py createsuperuser
```

Only create a superuser if one is needed. Follow the prompts and use separate credentials for local development.

### 6. Start the server

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Useful commands

```powershell
python manage.py check
python manage.py collectstatic --noinput
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

`python manage.py check --deploy` can report warnings in a local HTTP/DEBUG environment. Review production warnings in the actual HTTPS hosting environment; do not weaken production settings just to silence local warnings.

## Environment variables

Production configuration uses:

- `DEBUG` — `False` in production.
- `DJANGO_SECRET_KEY` — long, unique random secret; never commit it.
- `ALLOWED_HOSTS` — comma-separated hostnames, without `https://`.
- `CSRF_TRUSTED_ORIGINS` — comma-separated full origins, including `https://`.
- `DATABASE_URL` — PostgreSQL connection URL supplied by the hosting provider.

Never commit `.env`, credentials, secret keys, or the local `db.sqlite3`. The `.gitignore` is intended to exclude these files.

## Deployment

**Production deployment is not yet live.** The repository includes a Procfile, Gunicorn, WhiteNoise, PostgreSQL URL support, and environment-driven Django settings to prepare for later hosting.

See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md). Deploy closer to the demonstration date and verify database persistence, static assets, HTTPS, and all application workflows.

## Screenshots

Add genuine screenshots of the current application to `docs/screenshots/` and link them here. Suggested screens: dashboard, product list, product form, sales entry, sales history/analytics, stock alerts, and login.

## Repository

[GitHub — rahibhojak/retailpulse](https://github.com/rahibhojak/retailpulse)

## Notes

- RetailPulse does not use machine learning or AI features.
- Local SQLite data is not automatically transferred to production PostgreSQL.
- Before a live demonstration, initialize the production database, run migrations, create production user accounts, and test the complete workflow.
