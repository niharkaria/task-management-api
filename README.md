# Task Management API 🚀

A production-style REST API built with FastAPI and PostgreSQL featuring JWT authentication, task ownership, and async operations.

## Features
- ✅ JWT Authentication (Register & Login)
- ✅ Async API with FastAPI
- ✅ PostgreSQL with SQLAlchemy ORM
- ✅ Task ownership & privacy
- ✅ Soft delete
- ✅ Pagination
- ✅ Password hashing with bcrypt
- ✅ Database migrations with Alembic

## Tech Stack
- **FastAPI** - Web framework
- **PostgreSQL** - Database
- **SQLAlchemy** - ORM
- **Alembic** - Database migrations
- **JWT** - Authentication
- **Passlib** - Password hashing
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

## Project Structure
task-management-api/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── auth/
│   │   └── utils.py
│   ├── crud/
│   │   └── task.py
│   ├── dependencies/
│   │   └── auth.py
│   ├── models/
│   │   ├── task.py
│   │   └── user.py
│   ├── routes/
│   │   ├── task.py
│   │   └── auth.py
│   └── schemas/
│       ├── task.py
│       └── user.py
├── alembic/
├── alembic.ini
├── requirements.txt
├── .env
└── README.md

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/task-management-api.git
cd task-management-api
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create `.env` file
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/task_management_db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
APP_NAME=Task Management API

### 5. Create database
```bash
# In PostgreSQL
CREATE DATABASE task_management_db;
```

### 6. Run migrations
```bash
alembic upgrade head
```

### 7. Start server
```bash
uvicorn app.main:app --reload
```

### 8. Open Swagger UI
http://localhost:8000/docs

## API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /auth/register | Register new user |
| POST | /auth/login | Login and get JWT token |

### Tasks
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tasks/ | Get all your tasks |
| POST | /tasks/ | Create new task |
| GET | /tasks/{id} | Get specific task |
| PUT | /tasks/{id} | Update task |
| DELETE | /tasks/{id} | Soft delete task |

## Pagination
GET /tasks/?skip=0&limit=10

## Authentication
All task endpoints require JWT token:

Authorization: Bearer <your_token>

## Status Codes

200 - Success
201 - Created
401 - Unauthorized
403 - Forbidden
404 - Not Found
500 - Server Error

## License
MIT License - feel free to use this project!

## Author
Nihar