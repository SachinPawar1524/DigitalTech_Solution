# DigitalTech Solution — Final Year Mega Project

A Django-powered academy website with HTML/CSS/JavaScript frontend and MySQL storage.

## Main features
- DTS logo and DigitalTech / Solution brand header with equal 4 cm identity area
- Public website, academy services, course listings and course detail pages
- Course duration, mode, fee and editable course images
- Admission enquiry form saved to MySQL
- Django-authenticated admin login, server-side validation and CSRF protection
- Admin dashboard: student data, academy info, admission enquiries, course management and quick actions
- Django Admin record management, student fee data and announcement model
- Responsive mobile/desktop styling

## Setup (Windows PowerShell)
1. Install Python 3.10+ and MySQL 8+.
2. Open terminal in this project directory and run:
   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
3. Create MySQL DB and user:
   ```sql
   CREATE DATABASE digitaltech_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER 'digitaltech_user'@'localhost' IDENTIFIED BY 'change-this-password';
   GRANT ALL PRIVILEGES ON digitaltech_db.* TO 'digitaltech_user'@'localhost';
   FLUSH PRIVILEGES;
   ```
4. Copy `.env.example` to `.env`; set MySQL credentials and a unique Django secret key.
5. Run:
   ```powershell
   python manage.py makemigrations core
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py seed_courses
   python manage.py runserver
   ```
6. Open `http://127.0.0.1:8000/`
   - Admin login: `/accounts/login/`
   - Django Admin: `/django-admin/`

Create your own staff/superuser account with `createsuperuser`. Do not hardcode administrator credentials in JavaScript. After valid Django authentication, the dashboard shows a happy-face success popup. Invalid credentials display “Invalid username or password” after pressing Continue.

Course fees/durations are sample placeholders—adjust them for your actual batches in Django Admin. For production deployment set `DEBUG=False`, configure HTTPS, secrets, database backups, allowed hosts and static/media hosting.
