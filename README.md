<div align="center">

<img src="https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django&logoColor=white"/>
<img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/DRF-REST%20API-ff1709?style=for-the-badge&logo=django&logoColor=white"/>
<img src="https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white"/>
<img src="https://img.shields.io/badge/JWT-Auth-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white"/>
<img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white"/>

<br/><br/>

# 🎓 EduTrack — Student Management System

### A full-stack Django web application to manage students, departments, courses and academic records — with a REST API, JWT authentication, and a modern role-based dashboard.

<br/>

[Features](#-features) • [Tech Stack](#-tech-stack) • [Getting Started](#-getting-started) • [API Docs](#-api-endpoints) • [Project Structure](#-project-structure) • [Screenshots](#-screenshots)

</div>

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 Role-Based Access | Three roles — **Admin**, **Teacher**, **Student** — each with scoped permissions |
| 👨‍🎓 Student CRUD | Full create, read, update, delete for student records |
| 🏛️ Departments & Courses | Link students to departments and enrol them in multiple courses |
| 🔑 JWT REST API | Secure API with JWT token auth via Django REST Framework |
| 🔍 Search & Filter | Live name search + DRF filter/ordering backends on the API |
| 📄 Pagination | API responses paginated (5 per page, configurable) |
| 🖼️ Photo Upload | Profile picture for users, student photo with Pillow processing |
| 📊 CGPA Tracking | Colour-coded CGPA badges (green / amber / red) |
| 💅 Modern UI | Sidebar layout, Bootstrap 5, gradient cards, fade-in animations |
| 📱 Responsive | Works on desktop, tablet and mobile |

---

## 🛠️ Tech Stack

```
Backend      →  Django 6.0  |  Python 3.14
API          →  Django REST Framework  |  SimpleJWT
Database     →  SQLite (dev)  /  PostgreSQL (prod)
Frontend     →  Bootstrap 5.3  |  Bootstrap Icons  |  Custom CSS
Auth         →  Custom AbstractUser  |  Role-based mixins
Filtering    →  django-filter  |  DRF SearchFilter  |  OrderingFilter
Images       →  Pillow
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip
- Git

### 1 — Clone the repo

```bash
git clone https://github.com/your-username/edutrack.git
cd edutrack
```

### 2 — Create & activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### 4 — Apply migrations

```bash
python manage.py migrate
```

### 5 — Create a superuser

```bash
python manage.py createsuperuser
```

> Use the admin panel at `/admin/` to create Departments and Courses before registering students.

### 6 — Run the server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000** in your browser.

---

## 📁 Project Structure

```
edutrack/
│
├── accounts/                   # Custom user model, auth views, role mixins/decorators
│   ├── models.py               # CustomUser (AbstractUser + role + phone + photo)
│   ├── views.py                # Login, Logout, Register, Profile views
│   ├── forms.py                # RegisterForm (creates User + Student atomically)
│   ├── mixins.py               # AdminRequiredMixin, TeacherRequiredMixin
│   └── urls.py
│
├── students/                   # Core student management app
│   ├── models.py               # Student, Department, course models
│   ├── views.py                # CRUD class-based views
│   ├── forms.py                # StudentForm with CGPA validation
│   └── urls.py
│
├── api/                        # REST API app
│   ├── serializers.py          # StudentSerializer, StudentWriteSerializer
│   ├── views.py                # ListCreate + RetrieveUpdateDestroy API views
│   └── urls.py
│
├── student_management/         # Django project config
│   ├── settings.py
│   └── urls.py
│
├── templates/
│   ├── base.html               # Sidebar layout, topbar, messages
│   ├── home.html               # Dashboard with stat cards
│   ├── registration/           # login.html, register.html, profile.html
│   └── students/               # list, detail, form, confirm_delete
│
├── static/
│   └── css/style.css           # 800+ line custom stylesheet
│
├── requirements.txt
└── manage.py
```

---

## 🔐 User Roles & Permissions

| Role | Dashboard | View Students | Add / Edit | Delete | Admin Panel |
|---|:---:|:---:|:---:|:---:|:---:|
| **ADMIN** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **TEACHER** | ✅ | ✅ | ✅ | ❌ | ❌ |
| **STUDENT** | ✅ | ✅ | ❌ | ❌ | ❌ |

---

## 🌐 API Endpoints

All API endpoints require a **Bearer JWT token** in the `Authorization` header except the token endpoints.

### Auth

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/token/` | Obtain access + refresh token |
| `POST` | `/api/token/refresh/` | Refresh access token |

### Students

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/students/` | List all students (paginated) |
| `POST` | `/api/students/` | Create a new student |
| `GET` | `/api/students/<id>/` | Retrieve a student |
| `PUT` | `/api/students/<id>/` | Full update |
| `PATCH` | `/api/students/<id>/` | Partial update |
| `DELETE` | `/api/students/<id>/` | Delete a student |

### Example — Get Token

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "yourpassword"}'
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGci...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGci..."
}
```

### Example — List Students

```bash
curl http://127.0.0.1:8000/api/students/ \
  -H "Authorization: Bearer <access_token>"
```

### Query Parameters

```
/api/students/?search=angel        # search by name
/api/students/?ordering=cgpa       # order by CGPA ascending
/api/students/?ordering=-cgpa      # order by CGPA descending
/api/students/?page=2              # pagination
```

---

## 🗄️ Data Models

```python
# CustomUser (accounts)
username | first_name | last_name | email | phone | role | profile_picture

# Student (students)
user (OneToOne) | first_name | last_name | email | phone
dob | gender | cgpa | photo | department (FK) | courses (M2M)

# Department (students)
name | building

# course (students)
name | code | credits
```

---

## 🔧 Configuration

Key settings in `student_management/settings.py`:

```python
AUTH_USER_MODEL = 'accounts.CustomUser'

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 5,
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=5),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    'ROTATE_REFRESH_TOKENS': True,
}
```

---

## 📸 Screenshots

> **Login Page** — Dark gradient auth layout with glowing card

> **Dashboard** — Welcome banner, 4 vivid stat cards, quick actions

> **Student List** — Searchable table with avatar initials, dept tags, CGPA colour badges

> **Student Detail** — Gradient profile header, info grid, course badges

> **Register Page** — Two-section form (Account + Student details)

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch — `git checkout -b feature/amazing-feature`
3. Commit your changes — `git commit -m "Add amazing feature"`
4. Push to the branch — `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

<div align="center">

Built with ❤️ by **Angel Beulah**

[![GitHub](https://img.shields.io/badge/GitHub-your--username-181717?style=flat-square&logo=github)](https://github.com/your-username)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://linkedin.com/in/your-profile)

⭐ Star this repo if you found it useful!

</div>
