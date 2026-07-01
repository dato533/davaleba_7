# 🎓 Student Management System

A Django web application for managing students, courses, and user authentication.

---

## Features

### Authentication
- User Registration
- User Login
- User Logout
- Custom User Model (Email, First Name, Last Name, Birthdate, Phone Number, Bio)
- Django Authentication

### Students
- View Students
- Add Student using Django Form
- Add Student using ModelForm

### Courses
- View Courses
- Create Course
- Edit Course
- Delete Course
- Delete Confirmation
- Edit Confirmation

### UI
- Responsive design
- Shared Base Template
- Navigation Bar
- Logout button on every page
- Django Messages
- Error handling

---

## Technologies

- Python 3
- Django
- HTML5
- CSS3
- JavaScript

---

## Project Structure

```
Django_Forms/
│
├── Django/
│   ├── templates/
│   │   └── Django/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
│
├── users/
│   ├── templates/
│   │   └── users/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
│
├── templates/
│   └── base.html
│
├── db.sqlite3
├── manage.py
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Go to project directory

```bash
cd Django_Forms
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Apply migrations

```bash
python manage.py migrate
```

Create superuser

```bash
python manage.py createsuperuser
```

Run server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

## Authentication

Users can

- Register
- Login
- Logout

After successful login the user is redirected to the Students page.

---

## Screenshots

- Login Page
- Register Page
- Students List
- Add Student
- Courses CRUD
- Edit Course

---

## Author

Created by Dato Nikolaishvili