# PrimeTrade AI — Authentication & Task Management API

PrimeTrade AI is a REST API built using FastAPI and PostgreSQL (psycopg2).  
It provides JWT-based authentication, role-based access control (RBAC), and a task management system.

The project demonstrates secure backend development with proper structure, validation, and scalability practices.

---

## 🚀 Setup Instructions

1. Create virtual environment:
```bash
python -m venv env
```

2. Activate environment:

Windows:
```bash
env\Scripts\activate
```

Mac/Linux:
```bash
source env/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment:
```bash
cp .env.example .env
```
Update database credentials inside `.env`.

5. Run the server:
```bash
uvicorn main:app --reload
```

Server: http://localhost:8000  
Docs: http://localhost:8000/docs  

---

## ⚙️ Environment Variables

- DATABASE_URL → PostgreSQL connection string  
- SECRET_KEY → JWT signing key  
- ACCESS_TOKEN_EXPIRE_MINUTES → Token expiry time  
- CORS_ORIGINS → Allowed frontend URLs  

---

## 📌 API Endpoints (/api/v1)

### Authentication
- POST /auth/register → Register user  
- POST /auth/login → Login & receive JWT  
- GET /auth/me → Get current user  
- GET /auth/users → Admin: list users  
- DELETE /auth/users/{id} → Admin: delete user  

### Tasks
- POST /tasks → Create task  
- GET /tasks → List own tasks  
- PUT /tasks/{id} → Update task (owner/admin)  
- DELETE /tasks/{id} → Delete task (owner/admin)  

---

## 🗂 Project Structure

- main.py → Entry point  
- app/core → Config & security utilities  
- app/db → Database session, schema, CRUD  
- app/services → Business logic  
- app/routes → API route handlers  
- app/middleware → JWT & RBAC guards  
- static/ → Basic frontend pages  

---

## 🗄 Database

Two tables auto-created on startup:

Users:
id | name | email (unique) | password (bcrypt) | role | created_at  

Tasks:
id | title | description | status | user_id (FK) | created_at | updated_at  

---

## 🔐 Security Features

- Password hashing using bcrypt  
- JWT authentication (HS256)  
- Role-based access control (user/admin)  
- Parameterized SQL queries  
- CORS configuration via environment variables  
- Pydantic request validation  

---

## 📈 Scalability

- Stateless JWT authentication  
- Connection pooling (2–10 connections)  
- Redis can be added for caching/rate limiting  
- Docker-ready setup  
- Can be extended into microservices  

---

## 📬 Postman

Import `postman_collection.json`.  
After login, set the received JWT token in the `token` variable.