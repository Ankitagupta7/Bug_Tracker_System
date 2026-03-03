# 🐛 BugHive — Bug Tracking System

A full-featured bug tracking system built with **Django**, **MySQL**, and a stunning dark industrial UI design.

---

## ✨ Features

- **Dashboard** with live stats and Chart.js visualizations
- **Bug tracking** with priority, status, type, and assignment
- **Project management** with team members
- **Comments** and activity feed per bug
- **Filtering & search** across all bugs
- **User authentication** (register, login, logout)
- **Admin panel** for full data management
- **Quick status updates** via AJAX
- **Responsive design** with dark theme

---

## 🚀 Quick Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create MySQL database
```sql
CREATE DATABASE bugtracker_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'buguser'@'localhost' IDENTIFIED BY 'yourpassword';
GRANT ALL PRIVILEGES ON bugtracker_db.* TO 'buguser'@'localhost';
FLUSH PRIVILEGES;
```

### 3. Configure database in `bugtracker/settings.py`
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'bugtracker_db',
        'USER': 'buguser',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

> **Note:** If you want to test quickly with SQLite, comment out the MySQL config and uncomment the SQLite section in settings.py.

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create superuser (admin)
```bash
python manage.py createsuperuser
```

### 6. Start the development server
```bash
python manage.py runserver
```

### 7. Visit the app
- App: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

---

## 📁 Project Structure

```
bugtracker/
├── bugtracker/          # Main Django project
│   ├── settings.py      # Configuration (DB, apps, etc.)
│   ├── urls.py          # Root URL configuration
│   └── wsgi.py          # WSGI entry point
├── bugs/                # Main app
│   ├── models.py        # Bug, Project, Comment, Activity models
│   ├── views.py         # All view logic
│   ├── forms.py         # Django forms
│   ├── urls.py          # App URL patterns
│   └── admin.py         # Admin configuration
├── templates/           # HTML templates
│   ├── base.html        # Base layout with sidebar
│   ├── bugs/            # Bug & project templates
│   └── registration/    # Auth templates
├── static/              # Static files (CSS, JS)
├── manage.py
└── requirements.txt
```

---

## 🗄️ Database Schema

### Tables (auto-created by Django migrations):
- `bugs_project` — Projects with name, description, members
- `bugs_bug` — Bug reports with all fields
- `bugs_comment` — Comments on bugs
- `bugs_attachment` — File attachments
- `bugs_bugactivity` — Audit log of all changes

---

## 🎨 Design

Built with a **dark industrial aesthetic**:
- Font: Syne (display) + Space Mono (code/labels)
- Color palette: Deep dark backgrounds with red accent (#ff4757)
- Subtle animated grid background
- Smooth hover transitions and entrance animations
- Chart.js for data visualization
- Bootstrap 5 for layout grid

---

## 🔧 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 4.2 |
| Database | MySQL 8.0 |
| Frontend | HTML5 + Bootstrap 5 |
| Charts | Chart.js 4 |
| Icons | Font Awesome 6 |
| Fonts | Google Fonts (Syne + Space Mono) |
