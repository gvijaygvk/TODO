# Family Todo List App

A collaborative todo list web application for families, featuring RESTful API, user registration, authentication, sharing, notifications, due dates, reminders, activity logs, and a Bootstrap-based UI.

## Features

- User registration, login, profile management
- JWT/Token authentication for API endpoints
- Create, update, delete, share todos with family members
- Set priority and due date
- Email notifications for due/overdue todos (prints to console in development)
- Activity log/history for each todo
- Responsive Bootstrap UI
- RESTful API endpoints for todos, user registration/profile, authentication

## Getting Started

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py makemigrations && python manage.py migrate`
4. Create a superuser: `python manage.py createsuperuser`
5. Run development server: `python manage.py runserver`
6. Access web UI at `http://localhost:8000/`
7. Access API at `/api/todos/`
8. API token: POST to `/api-token-auth/` with username and password

## Technologies

- Python, Django, Django REST Framework, Bootstrap
