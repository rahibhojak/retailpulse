# RetailPulse — Project Documentation

## 1. Project overview

**Project name:** RetailPulse  
**Project type:** Web-based Inventory and Sales Management System  
**Framework:** Django  
**Repository:** https://github.com/rahibhojak/retailpulse

RetailPulse is designed to centralize routine inventory and sales operations. It provides a web interface for maintaining product information, recording sales, monitoring stock levels, and reviewing operational information.

## 2. Problem statement

Retail operations need reliable ways to maintain product records, track available quantities, record sales, and identify when stock is running low. RetailPulse brings these workflows into one application so authorized users can work with shared inventory and sales records.

## 3. Objectives

1. Maintain structured product and stock information.
2. Record sales through a consistent application workflow.
3. Reflect sales-related stock deductions in inventory.
4. Highlight products at or below configured reorder levels.
5. Present inventory and sales information through dashboard and analytics screens.
6. Restrict application functions according to user roles.

## 4. Modules and scope

### Dashboard
A central starting point for key operational information available in the application.

### Inventory management
The Product model includes name, SKU, category, description, price, quantity, reorder level, creation timestamp, and update timestamp. SKU is configured as unique.

### Sales management
The sales module supports recording sales and viewing sales history. The implemented sales workflow uses a database transaction and stock deduction, helping keep the sale and inventory update together.

### Stock alerts
Products can be monitored against their configured reorder levels so low-stock items can be identified.

### Analytics
The application includes analytics views for reviewing sales and inventory information. Manager-level analytics and exports are restricted by the application's permission logic.

### Authentication and role-based access
Protected operational views require authentication. Manager and Staff roles have different permissions. Django Admin access is controlled separately through Django staff/superuser permissions and the project's admin configuration.

## 5. Technology stack

| Component | Technology | Role |
|---|---|---|
| Language | Python | Application logic |
| Framework | Django | Routing, views, models, authentication, administration |
| Local database | SQLite | Local development data |
| Planned production database | PostgreSQL | Hosted production data |
| Frontend | HTML, CSS, JavaScript, Django templates | User interface |
| Static assets | WhiteNoise | Production static-file serving |
| WSGI server | Gunicorn | Production application server |
| Version control | Git / GitHub | Source history |

## 6. High-level architecture

```text
Browser
   |
   v
Django URL routing (config)
   |
   v
Inventory and Sales views
   |
   v
Django models / ORM
   |
   v
SQLite (local) or PostgreSQL (production)
```

Django templates and static assets provide the presentation layer. Django authentication and permission checks protect restricted views. In production, Gunicorn serves the WSGI application and WhiteNoise handles collected static files.

## 7. Data and business rules

### Product data
The Product model contains `name`, `sku` (unique), `category`, `description`, `price`, `quantity`, `reorder_level`, `created_at`, and `updated_at`.

### Stock handling
The sales workflow deducts sold quantities from available stock. The operation is wrapped in a database transaction. Verify exact validation rules and edge cases against the current source code before presenting them as formal business rules.

### Low-stock identification
The reorder level is stored per product and is used to identify stock that needs attention.

## 8. Security and configuration

The Django settings read environment variables:
- `DEBUG`
- `DJANGO_SECRET_KEY`
- `ALLOWED_HOSTS`
- `CSRF_TRUSTED_ORIGINS`
- `DATABASE_URL`

When `DEBUG=False`, the current production settings enable SSL redirect, secure cookies, and HSTS. Review these against the actual hosting platform and HTTPS setup before production traffic.

The `.gitignore` excludes the local virtual environment, `.env` files, SQLite database, collected static files, and common editor/OS files. Keep credentials out of source control.

## 9. Local setup

See [README.md](README.md) for the full Windows PowerShell setup procedure. Core commands:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:DEBUG="True"
python manage.py migrate
python manage.py runserver
```

## 10. Verification performed during project preparation

The following checks were reported during local preparation:
- `python manage.py check` completed with no issues after setting `DEBUG=True` in the local PowerShell session and installing requirements.
- `python manage.py collectstatic --noinput` reported 132 static files copied.
- `python manage.py check --deploy` returned six deployment security warnings in the local development environment, including DEBUG enabled and development-only secret/HTTPS settings.
- The local development server started successfully after installing requirements.

These are local checks, not evidence of a live production deployment.

## 11. Final demonstration test checklist

Record the actual result and date when each test is performed.

| Area | Test |
|---|---|
| Authentication | Valid login and logout |
| Authorization | Verify Staff and Manager permissions |
| Inventory | Create, view, update, and delete products as permitted |
| SKU | Verify duplicate SKU values are rejected |
| Sales | Record a valid sale |
| Stock | Confirm stock decreases after a sale |
| Validation | Verify invalid or excessive quantities are handled correctly |
| Alerts | Confirm reorder-level products appear in alerts |
| Analytics | Confirm analytics and exports follow permissions |
| Admin | Confirm only authorized staff can access Django Admin |
| Persistence | Restart the app and verify records remain |
| Production | Verify PostgreSQL, HTTPS, static assets, and persistence on the hosted site |

## 12. Current status and limitations

- Local Django application: running in the development environment at the time of the latest test.
- Source repository: public GitHub repository.
- Production configuration: prepared but not yet validated against live PostgreSQL and HTTPS hosting.
- Deployment: intentionally deferred until closer to the college demonstration.
- Screenshots: add verified screenshots of the actual application before final submission.
- Production database: must be initialized independently; local SQLite records do not automatically transfer to PostgreSQL.

## 13. Possible future enhancements

- Automated database backups and restore procedure.
- Audit history for stock and sales changes.
- CSV/PDF reporting improvements.
- Automated tests for critical inventory and sales workflows.
- Deployment monitoring and error logging.

## 14. Conclusion

RetailPulse brings product inventory, sales recording, stock monitoring, role-based access, and analytics into a single Django web application. The repository and production-oriented configuration provide a foundation for a later hosted demonstration. Final production readiness depends on successful deployment, database initialization, and live workflow testing.
