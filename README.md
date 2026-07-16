# 🎓 EduTrack — Student Management System

A full-featured **Student Management System** built with **Django 6**, featuring role-based access control, a REST API, and a modern responsive UI.

---

## ✨ Features

- **Role-Based Access Control** — Admin, Teacher, and Student roles with fine-grained permissions
- **Student CRUD** — Create, view, edit, and delete student records
- **Department & Course Management** — Associate students with departments and multiple courses
- **User Authentication** — Register, login, logout, and profile pages
- **REST API** — JWT-authenticated API endpoints for student data (via Django REST Framework)
- **Modern UI** — Sidebar layout, Bootstrap 5, Bootstrap Icons, smooth animations
- **Search** — Live search across the student list
- **CGPA Color Coding** — Visual indicators for academic performance

---

## 🛠️ Tech Stack

| Layer        | Technology                        |
|--------------|-----------------------------------|
| Backend      | Django 6, Python 3.14             |
| Frontend     | Bootstrap 5.3, Bootstrap Icons    |
| Database     | SQLite (dev) / PostgreSQL (prod)  |
| API          | Django REST Framework + SimpleJWT |
| Auth         | Custom `AbstractUser` model       |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/edutrack.git
cd edutrack/Python1
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt Pillow
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create a superuser (Admin)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000** in your browser.

---

## 📁 Project Structure

```
Python1/
├── accounts/          # Custom user model, auth views, role mixins
├── students/          # Student, Department, Course models and views
├── api/               # DRF serializers and API views
├── student_management/ # Django project settings and URLs
├── templates/         # All HTML templates
│   ├── base.html
│   ├── home.html
│   ├── registration/  # login, register, profile
│   └── students/      # list, detail, form, delete
├── static/
│   └── css/style.css  # Custom stylesheet
└── manage.py
```

---

## 🔐 User Roles

| Role    | Permissions                                      |
|---------|--------------------------------------------------|
| ADMIN   | Full access — create, edit, delete, admin panel  |
| TEACHER | View and edit students, cannot delete             |
| STUDENT | View only                                        |

---

## 🌐 API Endpoints

| Endpoint                  | Method          | Auth     | Description              |
|---------------------------|-----------------|----------|--------------------------|
| `/api/token/`             | POST            | None     | Obtain JWT token pair    |
| `/api/token/refresh/`     | POST            | None     | Refresh access token     |
| `/api/students/`          | GET, POST       | JWT      | List / create students   |
| `/api/students/<id>/`     | GET, PUT, PATCH, DELETE | JWT | Retrieve / update / delete |

### Example: Get JWT Token

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "yourpassword"}'
```

---

## 📸 Screenshots

> Login page, Dashboard, Student List, and Student Detail views with the sidebar layout.

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👩‍💻 Author

Built by **Angel Beulah** — [GitHub](https://github.com/your-username)
