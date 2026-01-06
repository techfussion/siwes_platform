# SIWES Placement Platform

A Django-based platform connecting students with companies for SIWES/Internship placements.

## Setup Instructions

1. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Create superuser (optional):
   ```bash
   python manage.py createsuperuser
   ```

5. Run development server:
   ```bash
   python manage.py runserver
   ```

6. Access the application at: http://127.0.0.1:8000/

## Features

- Separate registration for Students and Companies
- Student profiles with skills, portfolio, and preferences
- Company profiles and placement postings
- Application management with status tracking (Applied → Shortlisted → Accepted/Rejected)
- Company reviews for students (editable for 7 days)
- Simple recommendation engine
- Quota management for placements

## User Roles

- **Students**: Browse placements, apply, manage applications, receive recommendations
- **Companies**: Post placements, manage applications, review accepted students