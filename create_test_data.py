#!/usr/bin/env python
"""
Django Test Script for Todo App
Run this script to create a test user and some sample todos
"""
import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todo_project.settings')
django.setup()

from django.contrib.auth.models import User
from todos.models import Todo

def create_test_data():
    # Create test user
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'User'
        }
    )
    
    if created:
        user.set_password('testpass123')
        user.save()
        print(f"Created test user: {user.username}")
    else:
        print(f"Test user already exists: {user.username}")
    
    # Create sample todos
    sample_todos = [
        {
            'title': 'Learn Django',
            'description': 'Complete Django tutorial and build a todo app'
        },
        {
            'title': 'Buy groceries',
            'description': 'Milk, eggs, bread, and vegetables'
        },
        {
            'title': 'Exercise',
            'description': '30 minutes of cardio or strength training'
        },
        {
            'title': 'Read a book',
            'description': 'Continue reading the current novel'
        }
    ]
    
    for todo_data in sample_todos:
        todo, created = Todo.objects.get_or_create(
            title=todo_data['title'],
            user=user,
            defaults={'description': todo_data['description']}
        )
        if created:
            print(f"Created todo: {todo.title}")
        else:
            print(f"Todo already exists: {todo.title}")
    
    print(f"\nTotal todos for {user.username}: {Todo.objects.filter(user=user).count()}")

if __name__ == "__main__":
    create_test_data()
    print("\nTest data created successfully!")
    print("You can now run the server with: python manage.py runserver")
    print("Login with username: testuser, password: testpass123")
