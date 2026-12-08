# Order and Delivery Management System (Django)

[![tests](https://github.com/eliasdphiri/Django-Order_and_Delivery_Management_System/actions/workflows/tests.yml/badge.svg)](https://github.com/eliasdphiri/Django-Order_and_Delivery_Management_System/actions/workflows/tests.yml)

## Overview

This repository documents the integration of an Order and Delivery Management System (ODMS) with a 3rd party Point of Sale (POS) and SQL database for efficient order processing, inventory tracking, and data management. The fully customizable ODMS system can be implemented to seamlessly integrate with a 3rd party POS system and SQL database, replacing off-the-shelf systems.

## System Components

### 1. Order and Delivery Management System (ODMS)

ODMS is the core component responsible for managing orders, recording inventory transactions, and serving as a data warehouse for key indicators related to inventory movements.

### 2. 3rd Party Point of Sale (POS)

A 3rd party POS system will serve as the frontend for order submission, and it will communicate seamlessly with ODMS to ensure real-time recording of transactions and accurate inventory tracking.

### 3. SQL Database

An external SQL database will be used together with the native sqlite3 database that ships with Django. The external database will serve as the source of truth for the system, storing approved entries from ODMS and facilitating efficient data retrieval.

## Integration Workflow

1. **Order Submission:**
   - Customers will submit orders through the 3rd party POS system.
   - The POS will communicate with ODMS to record orders in real-time.

2. **Inventory Tracking:**
   - ODMS will record stock movements as they occur, ensuring accurate and up-to-date inventory tracking.

3. **Data Warehouse:**
   - ODMS will serve as a data warehouse, hosting key indicators related to inventory movements for easy access and analysis.

4. **Error Detection:**
   - The real-time recording of transactions in ODMS will enable quick detection of data entry errors.

5. **Visibility into Stock Movements:**
   - ODMS will provide quick visibility into stock movements, allowing for timely decision-making.

6. **Push to Source of Truth Database:**
   - Approved entries will be pushed from ODMS to an external SQL database, ensuring data accuracy and integrity.

## Benefits

- **Quicker Detection of Data Entry Errors:** Real-time recording enables swift error identification and correction.
  
- **Enhanced Visibility:** ODMS provides quick visibility into stock movements for better decision-making.

- **Efficient Data Management:** The external SQL database acts as a reliable source of truth, ensuring data accuracy and integrity.

This integration aims to streamline the order and inventory management processes, offering a more efficient and error-resistant solution for any FMCG business. Feel free to refer to the documentation for further details and implementation guidelines.

## What is in this repository

A Django project (`DOMS`) with two apps and a database router:

| Path | Purpose |
| --- | --- |
| `DOMS/` | Project settings and URL configuration. |
| `odms/` | Orders, products, the staff dashboard pages and the models that mirror ERP tables. |
| `user/` | Registration, login, logout and customer profiles. |
| `routers/db_routers.py` | Routes each model to the local database or to the external SQL Server database. |
| `static/` | Project static files. |
| `media/` | Default profile image. Uploaded profile images are stored here and are not committed. |

What works today:

- Registration, login, logout and profile editing.
- Staff maintain the product list on the Products page and in the Django admin.
- A customer signs in, places an order on the page shown after login (`/index/`) and sees their own order records.
- Staff see all orders on the Orders page.

The summary cards and the "Latest transactions" table on the dashboard show static sample figures. The Deliveries, Transfers, Returns, Disposals, Customers, Vehicles, Users, Routes, Settings and Get Help pages are placeholders, and the Reports page shows sample charts.

## Requirements

- Python 3.12 (the version the project was tested on)
- The packages in `requirements.txt` (Django 5.2 LTS, django-crispy-forms, crispy-bootstrap4, Pillow)

The pages load Bootstrap, Bootstrap Icons, Chart.js and Chartist from public CDNs, so the browser needs internet access for the styling.

## Setup

```bash
git clone https://github.com/eliasdphiri/Django-Order_and_Delivery_Management_System.git
cd Django-Order_and_Delivery_Management_System

python -m venv .venv
# Windows (PowerShell):  .venv\Scripts\Activate.ps1
# Windows (Git Bash):    source .venv/Scripts/activate
# Linux and macOS:       source .venv/bin/activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

No configuration is needed for local development. With no environment variables set, the project runs with `DEBUG` on and stores everything in a local SQLite file (`db.sqlite3`).

Open http://127.0.0.1:8000/ for the login page, which is also the landing page. Use the Register link to create a customer account, or sign in with the superuser to see the staff dashboard. The Django admin is at http://127.0.0.1:8000/admin/.

To try the order flow: sign in as the superuser, add a product at `/products/`, sign out, then sign in as a customer and place an order.

## Running the tests

```bash
python manage.py test
```

The tests use a temporary SQLite database. They cover the models, the forms, the login redirects, registration, profiles, the order flow and the database routers.

## Environment variables

Settings are read from environment variables. You can also copy `.env.example` to `.env` in the project root: `DOMS/settings.py` loads that file on start, and real environment variables take precedence over it. Every variable is optional.

| Variable | Default | Purpose |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | A development placeholder | Django secret key. Required when `DJANGO_DEBUG` is off. |
| `DJANGO_DEBUG` | `True` | Set to `False` outside development. |
| `DJANGO_ALLOWED_HOSTS` | empty | Comma separated host names. Required when `DJANGO_DEBUG` is off. |
| `DJANGO_SQLITE_PATH` | `db.sqlite3` in the project root | Path of the local SQLite database. |
| `SAGEODMS_DB_NAME` | empty | Name of the external SQL Server database. |
| `SAGEODMS_DB_HOST` | empty | SQL Server host name or address. |
| `SAGEODMS_DB_PORT` | empty | SQL Server port. Empty uses the driver default. |
| `SAGEODMS_DB_USER` | empty | SQL Server login. |
| `SAGEODMS_DB_PASSWORD` | empty | SQL Server password. |
| `SAGEODMS_DB_DRIVER` | `ODBC Driver 17 for SQL Server` | Name of the installed ODBC driver. |
| `SAGEODMS_DB_EXTRA_PARAMS` | empty | Extra ODBC keywords, for example `Encrypt=yes;TrustServerCertificate=no`. |

The project refuses to start with `DJANGO_DEBUG=False` and the placeholder secret key. With `DJANGO_DEBUG=False` you also need to serve the static and media files yourself: run `python manage.py collectstatic` (output goes to `staticfiles/`) and point your web server at `staticfiles/` and `media/`.

## Enabling SQL Server

The project uses two database connections:

- `default`: the local SQLite database. It holds users, sessions, the admin log, profiles, products and orders. All migrations run here.
- `sageodms`: the external SQL Server database of the ERP system. It is optional and is only defined when both `SAGEODMS_DB_NAME` and `SAGEODMS_DB_HOST` are set.

`odms/models.py` contains unmanaged models (`managed = False`) that mirror ERP tables for sales reps, stock items, tills, warehouses, warehouse stock and warehouse transfer batches. When `sageodms` is enabled, `routers/db_routers.py` sends those models to SQL Server and `odms/admin.py` registers them in the Django admin as view only. Everything else stays on `default`. Without `sageodms` the ERP models are not queried and the whole project runs on SQLite.

Steps:

1. Install the Microsoft ODBC Driver for SQL Server on the machine.
2. Install the optional backend: `pip install mssql-django==2.0.0`
3. Set the `SAGEODMS_DB_*` variables (in the environment or in `.env`).
4. Run `python manage.py migrate` as usual. It only touches `default`.

Do not run `migrate --database=sageodms`. The ERP schema is owned by the ERP system. The router blocks every schema change on that connection, but the command would still create Django's own migration bookkeeping table there.

Questions or a similar project in mind? Reach me on [LinkedIn](https://www.linkedin.com/in/eliasdanphiri) or through [my website](https://eliasdanphiri-site.web.app).

## License

MIT. See [LICENSE](LICENSE). Third-party files under `static/` keep their own licenses.
