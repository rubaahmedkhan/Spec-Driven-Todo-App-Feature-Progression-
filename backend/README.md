# Todo App Backend

FastAPI backend service for the Todo application with JWT authentication and PostgreSQL database.

## Features

- ✅ JWT-based authentication (signup, login, logout)
- ✅ User registration with password hashing (bcrypt)
- ✅ RESTful API for task CRUD operations
- ✅ User data isolation (users can only access their own tasks)
- ✅ Async database operations with SQLModel
- ✅ Input validation with Pydantic
- ✅ CORS configuration for frontend integration
- ✅ Auto-generated API documentation (Swagger/ReDoc)

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL with SQLModel (async)
- **Authentication**: python-jose (JWT), passlib (password hashing)
- **Validation**: Pydantic
- **Server**: Uvicorn (ASGI)

## Getting Started

### Prerequisites

- Python 3.9+
- PostgreSQL 13+
- pip or uv package manager

### Installation

1. **Create virtual environment:**
   ```bash
   python -m venv venv

   # On Windows:
   venv\Scripts\activate

   # On macOS/Linux:
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and configure:
   - `DATABASE_URL`: PostgreSQL connection string
   - `BETTER_AUTH_SECRET`: JWT secret (must match frontend, min 32 chars)
   - `CORS_ORIGINS`: Allowed frontend origins (comma-separated)

4. **Set up database:**

   The application will automatically create tables on startup. Ensure PostgreSQL is running and the database exists.

   For production, consider using Alembic for migrations:
   ```bash
   alembic init alembic
   # Configure alembic.ini and create migrations
   alembic upgrade head
   ```

5. **Run the development server:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

6. **Access the application:**
   - API: http://localhost:8000
   - Interactive API docs (Swagger): http://localhost:8000/docs
   - Alternative API docs (ReDoc): http://localhost:8000/redoc

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── api/                 # API routes
│   │   └── routes/
│   │       ├── auth.py      # Authentication endpoints
│   │       └── tasks.py     # Task CRUD endpoints
│   ├── core/                # Core utilities
│   │   ├── config.py        # Configuration management
│   │   ├── security.py      # JWT and password utilities
│   │   └── dependencies.py  # FastAPI dependencies (auth)
│   ├── db/                  # Database
│   │   └── database.py      # Database connection and session
│   ├── models/              # SQLModel database models
│   │   ├── user.py          # User model
│   │   └── task.py          # Task model
│   └── schemas/             # Pydantic schemas (request/response)
│       ├── auth.py          # Auth schemas
│       └── task.py          # Task schemas
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variable template
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## API Endpoints

### Authentication

- `POST /auth/signup` - Create new user account
- `POST /auth/login` - Login with email and password
- `POST /auth/logout` - Logout (client-side token removal)

### Tasks

All task endpoints require JWT authentication via `Authorization: Bearer <token>` header.

- `GET /api/{user_id}/tasks` - List all tasks for authenticated user
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{task_id}` - Get specific task
- `PUT /api/{user_id}/tasks/{task_id}` - Update task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle task completion

**Note**: The `user_id` in the URL must match the authenticated user's ID (extracted from JWT token), otherwise a 403 Forbidden error is returned.

## Database Schema

### users table

| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID (string) | Primary Key |
| email | String(255) | Unique, Indexed |
| hashed_password | String(255) | - |
| created_at | DateTime | Default: now() |
| updated_at | DateTime | Default: now() |

### tasks table

| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID (string) | Primary Key |
| user_id | UUID (string) | Foreign Key → users.id, Indexed |
| title | String(255) | Required |
| description | String(2000) | Default: "" |
| completed | Boolean | Default: false, Indexed |
| created_at | DateTime | Default: now() |
| updated_at | DateTime | Default: now() |

## Environment Variables

| Variable | Description | Required | Example |
|----------|-------------|----------|---------|
| `DATABASE_URL` | PostgreSQL connection string | Yes | `postgresql+asyncpg://user:pass@localhost:5432/todoapp` |
| `BETTER_AUTH_SECRET` | JWT secret key (min 32 chars) | Yes | `your-secret-key-at-least-32-characters-long` |
| `JWT_ALGORITHM` | JWT signing algorithm | No | `HS256` (default) |
| `JWT_EXPIRATION_DAYS` | JWT token expiration in days | No | `7` (default) |
| `ENVIRONMENT` | Environment mode | No | `development` (default) |
| `CORS_ORIGINS` | Allowed CORS origins (comma-separated) | No | `http://localhost:3000` (default) |

**IMPORTANT**:
- `BETTER_AUTH_SECRET` must be identical to the frontend's `BETTER_AUTH_SECRET`
- Never commit `.env` files to version control
- Use strong, randomly generated secrets in production

## Security Features

- **Password Hashing**: Bcrypt with automatic salt generation
- **JWT Authentication**: Stateless authentication with 7-day expiration
- **CORS Protection**: Configurable allowed origins
- **SQL Injection Protection**: SQLModel ORM with parameterized queries
- **Input Validation**: Pydantic schemas validate all input data
- **User Data Isolation**: Row-level security (users can only access their own data)
- **Authorization**: JWT verification on all protected endpoints

## API Request/Response Examples

### Signup

**Request:**
```http
POST /auth/signup
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response (201 Created):**
```json
{
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com"
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "expiresAt": "2026-01-07T10:00:00Z"
}
```

### Create Task

**Request:**
```http
POST /api/550e8400-e29b-41d4-a716-446655440000/tasks
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "title": "Complete project documentation",
  "description": "Write comprehensive docs"
}
```

**Response (201 Created):**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Complete project documentation",
  "description": "Write comprehensive docs",
  "completed": false,
  "created_at": "2025-12-31T10:00:00Z",
  "updated_at": "2025-12-31T10:00:00Z"
}
```

## Error Responses

All errors follow this format:

```json
{
  "detail": "Human-readable error message",
  "status_code": 400,
  "error_type": "validation_error"
}
```

Error types:
- `validation_error` (400) - Invalid input data
- `auth_error` (401) - Missing or invalid JWT token
- `permission_error` (403) - Valid token but insufficient permissions
- `not_found` (404) - Resource not found
- `server_error` (500) - Internal server error

## Development

### Running with auto-reload:
```bash
uvicorn app.main:app --reload
```

### Database debugging:
Set `ENVIRONMENT=development` in `.env` to see SQL queries in logs.

### Testing with curl:

**Signup:**
```bash
curl -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

**Login:**
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

**Create Task:**
```bash
curl -X POST http://localhost:8000/api/{user_id}/tasks \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"title":"Test task","description":"Description"}'
```

## Deployment

### Using Docker (future):
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Using Railway/Render:
1. Connect GitHub repository
2. Set environment variables in platform dashboard
3. Deploy with automatic build detection

### Database Migration (Production):
For production deployments, set up Alembic for proper database migrations instead of relying on automatic table creation.

## Troubleshooting

### "Could not connect to database"
- Ensure PostgreSQL is running: `pg_isready`
- Check `DATABASE_URL` format: `postgresql+asyncpg://user:pass@host:port/dbname`
- Verify database exists: `psql -l`

### "Authentication failed"
- Ensure `BETTER_AUTH_SECRET` matches frontend
- Check JWT token is included in `Authorization: Bearer <token>` header
- Verify token hasn't expired (7 days default)

### "CORS error"
- Add frontend URL to `CORS_ORIGINS` in `.env`
- Ensure no trailing slashes in CORS origins
- Restart server after changing environment variables

## License

See the main project LICENSE file.

## Contributing

See main project README for contribution guidelines.
