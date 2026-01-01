
---

# 📕 `backend/CLAUDE.md`

```markdown
# 🧠 Backend – Todo REST API (Phase II)

This is the **backend service** for the Phase II Todo application.  
It provides secure REST APIs using **FastAPI**, **SQLModel**, and **Neon PostgreSQL**, with JWT verification for authentication.

---

## 🚀 Tech Stack

- **Python FastAPI**
- **SQLModel** (ORM)
- **Neon Serverless PostgreSQL**
- **JWT Authentication**
- **Spec-Kit Plus + Claude Code**

---

## 🎯 Responsibilities

- Expose RESTful API endpoints
- Verify JWT tokens issued by Better Auth
- Enforce user-level task isolation
- Persist tasks in PostgreSQL
- Return JSON responses only

---

## 🔐 Authentication & Security

### JWT Verification Flow

1. Frontend sends request with JWT token:
Authorization: Bearer <token>

2. Backend middleware:
- Extracts JWT
- Verifies signature using shared secret
- Decodes user ID
3. All queries are filtered by authenticated user

---

## 🔑 Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql+asyncpg://user:password@host/db
BETTER_AUTH_SECRET=your_shared_secret


⚠️ BETTER_AUTH_SECRET must match frontend config.

📡 API Endpoints

All endpoints require authentication.

| Method | Endpoint                           | Description       |
| ------ | ---------------------------------- | ----------------- |
| GET    | /api/{user_id}/tasks               | List all tasks    |
| POST   | /api/{user_id}/tasks               | Create new task   |
| GET    | /api/{user_id}/tasks/{id}          | Get task details  |
| PUT    | /api/{user_id}/tasks/{id}          | Update task       |
| DELETE | /api/{user_id}/tasks/{id}          | Delete task       |
| PATCH  | /api/{user_id}/tasks/{id}/complete | Toggle completion |


# 🛡 Authorization Rules

- Requests without JWT → 401 Unauthorized

- User ID in URL must match JWT user ID

- Users can only access their own tasks

🗄 Database Schema (Core)
tasks table

id
user_id
title
description
completed
created_at
updated_at

Indexes:

- tasks.user_id

- tasks.completed
