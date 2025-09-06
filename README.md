# Django Todo List App

A simple, bare-bones todo list application built with Django.

## Features

- User registration and authentication
- Create, read, update, and delete todos
- Mark todos as complete/incomplete
- Clean, responsive Bootstrap interface

## Setup Instructions

1. **Clone or download this repository**

2. **Install dependencies** (already done):
   ```bash
   pip install django django-crispy-forms crispy-bootstrap5
   ```

3. **Run database migrations** (already done):
   ```bash
   python manage.py migrate
   ```

4. **Create test data** (already done):
   ```bash
   python create_test_data.py
   ```

5. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

6. **Open your browser** and go to: `http://127.0.0.1:8000`

## Usage

### Login
- Username: `testuser`
- Password: `testpass123`

### Features Available:
- **View todos**: See all your todos on the main page
- **Add todo**: Click "Add Todo" to create a new task
- **Edit todo**: Click "Edit" next to any todo to modify it
- **Delete todo**: Click "Delete" to remove a todo
- **Toggle completion**: Click "Complete"/"Undo" to mark todos as done

### Create New Users
- Click "Register" to create a new account
- Each user has their own separate todo list

## File Structure

```
django_todo_list/
├── todos/                  # Main app
│   ├── models.py          # Todo model
│   ├── views.py           # View logic
│   ├── forms.py           # Forms
│   ├── urls.py            # URL routing
│   └── admin.py           # Admin interface
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── registration/      # Login/register templates
│   └── todos/             # Todo-specific templates
├── todo_project/          # Django project settings
├── manage.py              # Django management script
└── create_test_data.py    # Test data creation script
```

## Model

The `Todo` model is simple and includes:
- `title`: The todo title (required)
- `description`: Optional description
- `completed`: Boolean for completion status
- `created_at`: Timestamp when created
- `user`: Link to the user who owns the todo

## Technologies Used

- **Django 5.2.6**: Web framework
- **Bootstrap 5**: CSS framework for styling
- **SQLite**: Database (default Django database)
- **Crispy Forms**: Better form rendering

This is a minimal, functional todo application perfect for learning Django basics or as a starting point for more complex projects.
