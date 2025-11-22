# BasicProject - Employee Management Django Project

## Project Description
BasicProject is a simple Django web application that manages employee information. It allows users to view a list of employees and detailed information about each employee, including their photo, designation, email, and phone number. The project demonstrates basic Django setup, models, views, templates, and static/media file handling.

## Project Structure
```
BasicProject/
│
├── BasicProject/                    # Main project configuration folder
│   ├── __init__.py
│   ├── settings.py                 # Project settings and configurations
│   ├── urls.py                     # Root URL routing for project
│   ├── wsgi.py                    # WSGI entry point for deployment
│   ├── asgi.py                    # ASGI entry point (optional)
│
├── app1/                          # Main Django app for employee management
│   ├── __init__.py
│   ├── admin.py                   # Admin site registrations
│   ├── apps.py                   # App configuration
│   ├── models.py                 # Data models (Employee model)
│   ├── views.py                  # Views logic (list and detail views)
│   ├── urls.py                   # URL routing for app1 views
│   ├── templates/                # HTML templates for rendering views
│   │   ├── index.html             # Employee list page template
│   │   └── employee_detail.html   # Employee detail page template
│   ├── static/                   # Static files such as CSS, JS
│   │   └── css/
│   │       └── style.css          # Custom CSS styling
│   ├── migrations/               # Database migrations
│
├── db.sqlite3                     # SQLite database file (auto-generated)
├── manage.py                     # Django project management script
├── media/                        # Uploaded media files storage folder
│   └── images/                   # Employee photos uploaded here
│
└── README.md                     # This file

## Features
- List all employees with basic details
- View detailed information of an individual employee with photo
- Admin interface for managing employees (Django admin)
- Static and media file handling for CSS and employee images

## Setup and Deployment Instructions

### Prerequisites
- Python 3.x installed
- Django version 5.2.8 (same as used in this project)
- Virtual environment recommended for dependency management

### Installation Steps
1. Clone the repository or copy the project folder to your local machine.
2. Navigate into the project root directory:
   ```bash
   cd BasicProject
   ```
3. (Optional but recommended) Create and activate a virtual environment:
   ```bash
   python -m venv env
   source env/bin/activate   # On Windows use `env\Scripts\activate`
   ```
4. Install dependencies:
   ```bash
   pip install django==5.2.8
   ```
5. Apply database migrations:
   ```bash
   python manage.py migrate
   ```
6. Create a superuser for Django admin (optional but useful):
   ```bash
   python manage.py createsuperuser
   ```
7. Collect static files (for production deployment):
   ```bash
   python manage.py collectstatic
   ```

### Running the Development Server
Start this command from the project root:
```bash
python manage.py runserver
```
Open your browser and navigate to `http://127.0.0.1:8000/app1/` to see the employee list page.

### Media and Static Files
- Employee photos are saved under the `media/images/` directory.
- Static files (CSS) are located under `app1/static/`.
- Both media and static are properly configured in `settings.py`.

## Project URL Endpoints

| Path               | Description                        |
|--------------------|----------------------------------|
| `/app1/`            | Employee list page                |
| `/app1/<int:pk>/`   | Employee detail for given ID      |
| `/admin/`           | Django admin panel                |

## Notes
- This project is currently configured for development with `DEBUG=True`.
- For production, update `ALLOWED_HOSTS` in settings.py and use a suitable web server setup.
- SQLite database is used for ease of setup; for production consider using PostgreSQL or MySQL.

---

This README provides an overview to deploy and understand the BasicProject employee management system.
