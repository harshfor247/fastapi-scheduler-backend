# 🕒 FastAPI Scheduler Microservice

A production-ready backend microservice for scheduling and managing jobs built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy (async)**.

---

## 🚀 Features
- Create, list, and view scheduled jobs
- Async PostgreSQL integration with SQLAlchemy
- Dockerized setup
- Alembic for database migrations
- Fully modular, production-grade project layout

---

## 🧩 API Endpoints
| Method | Endpoint       | Description                |
|---------|----------------|----------------------------|
| GET     | `/jobs`        | List all jobs              |
| GET     | `/jobs/{id}`   | Retrieve job by ID         |
| POST    | `/jobs`        | Create a new job           |
| GET     | `/healthz`     | Health check endpoint      |

---

## ⚙️ Setup & Run

### **1️⃣ Clone**
```bash
git clone https://github.com/yourusername/fastapi-scheduler-backend.git
cd fastapi-scheduler-backend
