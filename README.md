# 📝 Notes API (FastAPI + SQLAlchemy + JWT)

A production-ready backend API for managing notes with authentication, built using **FastAPI**, **SQLAlchemy**, and **JWT Authentication**.

---

## 🚀 Features

- ✅ CRUD Operations for Notes
- 🔐 JWT Authentication (Register & Login)
- 🧠 Secure Password Hashing (bcrypt)
- 📄 Pagination & Filtering
- 🗄️ SQLAlchemy ORM
- 🔄 Alembic Migrations
- ⚡ FastAPI high-performance APIs
- 📘 Swagger API Docs

---

## 🧱 Tech Stack

- **Backend:** FastAPI
- **Database:** SQLite (extendable to PostgreSQL)
- **ORM:** SQLAlchemy
- **Migrations:** Alembic
- **Auth:** JWT (python-jose)
- **Package Manager:** uv ⚡

---

## 📁 Project Structure

```text
app/
 ├── main.py
 ├── routes/
 │    ├── notes.py
 │    └── auth.py
 ├── models/
 │    ├── note.py
 │    └── user.py
 ├── schemas/
 │    ├── note.py
 │    └── user.py
 ├── services/
 │    ├── note_service.py
 │    └── auth_service.py
 ├── db/
 │    ├── database.py
 │    ├── base.py
 │    └── deps.py
 └── core/
      ├── security.py
      └── deps.py
```

---

## ⚙️ Setup & Installation (using uv)

### 1️⃣ Install uv

```bash
pip install uv
```

---

### 2️⃣ Create project environment

```bash
uv venv
```

Activate:

```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
uv pip install -r requirements.txt
```

---

### 4️⃣ Run database migrations

```bash
alembic upgrade head
```

---

### 5️⃣ Start the server

```bash
uvicorn app.main:app --reload
```

---

### 6️⃣ Open API docs

```
http://127.0.0.1:8000/docs
```

---

## 🔐 Authentication Flow

### Register

```http
POST /auth/register
```

```json
{
  "username": "Dev",
  "password": "abc"
}
```

---

### Login

```http
POST /auth/login
```

```json
{
  "username": "Dev",
  "password": "abc"
}
```

Response:

```json
{
  "access_token": "your_jwt_token",
  "token_type": "bearer"
}
```

---

### Use Token

```
Authorization: Bearer <your_token>
```

---

## 📝 Notes API

### Create Note

```
POST /notes
```

---

### Get Notes (Pagination + Filtering)

```
GET /notes?page=1&size=10&title=fastapi
```

---

### Get Note by ID

```
GET /notes/{id}
```

---

### Update Note

```
PUT /notes/{id}
```

---

### Delete Note

```
DELETE /notes/{id}
```

---

## 📄 Pagination & Filtering

| Parameter | Description                  |
| --------- | ---------------------------- |
| page      | Page number (default: 1)     |
| size      | Number of records (max: 100) |
| title     | Filter notes by title        |

---

## 🧠 Key Concepts Implemented

- Layered Architecture (Routes → Services → DB)
- DTO Pattern (Request/Response Models)
- JWT Authentication
- Password Hashing
- Pagination & Filtering
- Database Migrations with Alembic

---

## 🔥 Best Practices Followed

- ❌ No plain password storage
- ❌ No sensitive data exposure
- ✅ Clean architecture
- ✅ Dependency injection
- ✅ Input validation
- ✅ Scalable API design

---

## ⚠️ Future Improvements

- 🔐 Role-Based Access Control
- 📦 Standard API response format
- 🐳 Docker support
- 🌍 Deployment (AWS / Render)
- 🔍 Search optimization

---

## 🧪 Testing

Use:

- Swagger UI → `/docs`
- Postman

Test scenarios:

- Invalid login
- Unauthorized access
- Pagination edge cases
- Input validation errors

---

## 👨‍💻 Author

**Manu Tyagi**
Backend Developer (Python)

---

## ⭐ Support

If you found this useful:

👉 Star the repo
👉 Share with others
👉 Build more features 🚀

---
