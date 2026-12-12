# College Event Management System

A Django-based college event management application with MySQL database support. The project includes student accounts, event discovery, event creation, event registration, and a user dashboard.

## Technology stack
- Python 3.10+
- Django 5
- MySQL
- HTML, CSS, Bootstrap 5

## Features
- Student sign-up, login, and logout
- Browse upcoming events and filter by category
- View event details, venue, date, capacity, and registration deadline
- Register for an event (duplicate registrations are prevented)
- View and cancel personal registrations
- Create events and edit events created by the signed-in user
- Django admin interface for managing events and registrations

## Prerequisites
Install Python 3.10 or later and MySQL Server. On Windows, install the MySQL development prerequisites needed by `mysqlclient`. If `mysqlclient` installation is difficult, use a compatible MySQL driver setup for your environment rather than committing database credentials.

## Setup (Windows PowerShell)

1. Clone the repository and enter the folder:
   ```powershell
   git clone https://github.com/YOUR-USERNAME/College-Event-Management-System.git
   cd College-Event-Management-System
   ```

2. Create and activate a virtual environment:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

4. Create the MySQL database:
   ```sql
   CREATE DATABASE college_events CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

5. Copy `.env.example` to `.env` and update the values for your local MySQL account. Generate a secure Django secret key for any deployment. Never commit `.env`.

6. Apply migrations and create an admin user:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

7. Start the development server:
   ```powershell
   python manage.py runserver
   ```

8. Open http://127.0.0.1:8000/ in your browser. The admin panel is at http://127.0.0.1:8000/admin/.

## Important notes
- This is a starter project. Review, test, and customize it before presenting it as completed work.
- Configure `DEBUG=False`, `ALLOWED_HOSTS`, HTTPS, secure cookies, and a production secret key before deployment.
- Do not upload passwords, `.env`, database dumps containing personal data, or real student information.
- Event creation is available to authenticated users in this starter version. For a production college deployment, restrict event creation to authorized organizers or staff.
- Automated tests and deployment configuration should be added before production use.

## Suggested screenshots for your portfolio
1. Home page showing upcoming events
2. Event listing and category filter
3. Event detail and registration
4. Student dashboard
5. Django admin event management

## Project structure
```text
college_event_management/
├── config/          # Django project settings and URL configuration
├── events/          # Event and registration app
├── templates/       # HTML templates
├── static/css/      # Custom styles
├── .env.example     # Example environment variables
├── .gitignore
├── manage.py
└── requirements.txt
```
