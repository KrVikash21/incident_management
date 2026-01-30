````
# 🚨 Incident Management System – Backend Setup Guide

This document explains how to set up and run the **Django backend** with **PostgreSQL**, **MinIO**, **Celery**, and **WebSocket support**.

---

## 1️⃣ Create Virtual Environment

Make sure **Python 3.10+** is installed.

```bash
python -m venv venv
````

---

## 2️⃣ Activate Virtual Environment & Install Dependencies

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

### Install requirements

```bash
pip install -r requirements.txt
```

---

## 3️⃣ PostgreSQL Configuration

Ensure **PostgreSQL is running**.

### Create Database & User (Example)

```sql
CREATE DATABASE incident_db;
CREATE USER incident_user WITH PASSWORD 'password';
GRANT ALL PRIVILEGES ON DATABASE incident_db TO incident_user;
```

### `.env` Configuration

Create a `.env` file in the project root:

```env
DATABASE_NAME='incident_db'
DATABASE_USER='incident_user'
DATABASE_PASSWORD='incident_pass'
DATABASE_HOST='localhost'
DATABASE_PORT='5432'
```

⚠️ Make sure the database credentials are correct.

---

## 4️⃣ MinIO Setup (Required for Report Download)

MinIO must be running to download generated reports.

### Start MinIO

```bash
minio server ~/minio --console-address ":9001"
```

### MinIO `.env` Configuration

```env
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin
MINIO_USE_SSL=False
MINIO_BUCKET_NAME=incident-reports
```

⚠️ **Important**
✅ `localhost:9000`

---

## 5️⃣ Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 6️⃣ Create Superuser (Admin Panel Access)

```bash
python manage.py createsuperuser
```

Admin panel URL:

```
http://localhost:8000/admin/
```

---

## 7️⃣ Run Celery Worker (Background Tasks)

Celery is required for background processes such as **incident report generation**.

```bash
celery -A incident_management_system worker -l info --pool=solo
```

⚠️ Ensure the configured **broker** (Redis / RabbitMQ) is running before starting Celery.

---

## 8️⃣ Run Backend Server (WebSocket Support)

### Recommended (Daphne – WebSocket Enabled)

```bash
daphne -b 0.0.0.0 -p 8000 incident_management_system.asgi:application
```

### Development Only

```bash
python manage.py runserver
```

⚠️ Use **Daphne** for:

* WebSocket connections
* Real-time print progress updates
* Background task notifications
*`celery -A incident_management_system worker -l info --pool=solo`
---

## 9️⃣ Open Frontend Application

Ensure the frontend is running, then open:

```
http://localhost:5173
```
Or do `cd frontend`  and then run `./start_frontend.sh`
---

## ✅ Setup Checklist

* [x] Virtual environment created & activated
* [x] Dependencies installed
* [x] PostgreSQL running and configured
* [x] `.env` file properly set
* [x] MinIO running (for report downloads)
* [x] Celery worker running
* [x] Daphne running for WebSockets
* [x] Frontend running

---

## 🧠 Notes

* Celery handles long-running background tasks
* WebSocket progress updates are scoped by `task_id`
* MinIO is required only if report download is enabled

---

🎉 **Setup complete — you’re ready to go!**

```
```
