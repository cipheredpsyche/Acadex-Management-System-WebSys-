# Use XAMPP (phpMyAdmin / MySQL) as the Acadex database

Acadex still works with SQLite by default. These steps switch it to XAMPP's MySQL so every
record (users, tasks, subjects, reset requests ...) is stored in a database you can open in phpMyAdmin.
Only the settings change - no page or feature changes.

## 0. (Optional) Keep your current data
Do this BEFORE switching, with the website stopped and the venv on:
    python manage.py dumpdata --natural-foreign --natural-primary -e contenttypes -e auth.Permission --indent 2 -o data.json
Skip this if you are happy to start with the demo data (step 7).

## 1. Start XAMPP
Open the XAMPP Control Panel and click **Start** next to **MySQL** (Apache is only needed for phpMyAdmin).

## 2. MariaDB version
XAMPP's MariaDB is often 10.4 (shown on the phpMyAdmin home page). Django 6 officially wants 10.6+, so
settings.py turns that version check off when DB_ENGINE=mysql. If `migrate` shows an error, send it to your helper.

## 3. Create the empty database
phpMyAdmin -> **New** -> name `acadex` -> collation `utf8mb4_unicode_ci` -> **Create**.
Do NOT import anything. Django makes the tables itself.

## 4. Create the .env file
In VS Code, inside the `acadex_django` folder (next to manage.py): New File -> `.env`, paste:
    DB_ENGINE=mysql
    DB_NAME=acadex
    DB_USER=root
    DB_PASSWORD=
    DB_HOST=127.0.0.1
    DB_PORT=3306
(The .env file is ignored by Git, so your password never goes to GitHub.)

## 5. Install the new driver
    python -m pip install -r requirements.txt

## 6. Build the tables
    python manage.py migrate

## 7. Fill it
Either demo data:        python manage.py seed_demo
Or your old data (step 0): python manage.py loaddata data.json

## 8. Run
    python manage.py runserver
Then refresh phpMyAdmin -> `acadex` -> you will see tables such as core_user, core_task, core_subject.
Every new student, task or reset request shows up there.

## Go back to SQLite
Delete the `.env` file (or change DB_ENGINE=mysql to DB_ENGINE=sqlite) and restart the server.

## Good to know
- XAMPP only exists on your own computer. A deployed website cannot reach it. For a live site use
  SQLite, or a hosted MySQL/PostgreSQL database with the same DB_* values on the host.
- Back up: phpMyAdmin -> acadex -> Export.
- XAMPP's default `root` user with an empty password is fine for local class work only.
