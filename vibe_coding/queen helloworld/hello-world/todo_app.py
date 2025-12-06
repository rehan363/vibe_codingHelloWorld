#!/usr/bin/env python3
\"\"\"
Simple Todo Application
This application allows users to manage their tasks through a command-line interface.
\"\"\"

import json
import os
from datetime import datetime


class TodoApp:
    def __init__(self, data_file=\"todos.json\"):
        self.data_file = data_file
        self.todos = self.load_todos()
    
    def load_todos(self):
        \"\"\"Load todos from a JSON file.\"\"\"
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return []
    
    def save_todos(self):
        \"\"\"Save todos to a JSON file.\"\"\"
        with open(self.data_file, 'w') as f:
            json.dump(self.todos, f, indent=2)
    
    def add_todo(self, task):
        \"\"\"Add a new todo.\"\"\"
        todo = {
            \"id\": len(self.todos) + 1,
            \"task\": task,
            \"completed\": False,
            \"created_at\": datetime.now().isoformat()
        }
        self.todos.append(todo)
        self.save_todos()
        return todo
    
    def list_todos(self):
        \"\"\"Return all todos.\"\"\"
        return self.todos
    
    def mark_completed(self, todo_id):
        \"\"\"Mark a todo as completed.\"\"\"
        for todo in self.todos:
            if todo[\"id\"] == todo_id:
                todo[\"completed\"] = True
                self.save_todos()
                return True
        return False
    
    def delete_todo(self, todo_id):
        \"\"\"Delete a todo.\"\"\"
        original_length = len(self.todos)
        self.todos = [todo for todo in self.todos if todo[\"id\"] != todo_id]
        if len(self.todos) < original_length:
            self.save_todos()
            return True
        return False


def print_menu():
    \"\"\"Display the menu options.\"\"\"
    print(\"\\n\" + \"=\"*40)
    print(\"TODO APPLICATION\")
    print(\"=\"*40)
    print(\"1. Add new todo\")
    print(\"2. View all todos\")
    print(\"3. Mark todo as completed\")
    print(\"4. Delete todo\")
    print(\"5. Exit\")
    print(\"=\"*40)


def print_todos(todos):
    \"\"\"Print all todos with their status.\"\"\"
    if not todos:
        print(\"\\nNo todos found. Add some tasks!\")
        return
    
    print(\"\\nYour todos:\")
    print(\"-\" * 50)
    for todo in todos:
        status = \"✓\" if todo[\"completed\"] else \"○\"
        print(f\"{todo['id']}. [{status}] {todo['task']}\")
        print(f\"    Created: {todo['created_at'][:10]}\")
        print()


def main():
    \"\"\"Main application loop.\"\"\"
    app = TodoApp()
    
    while True:
        print_menu()
        choice = input(\"Enter your choice (1-5): \").strip()
        
        if choice == \"1\":
            task = input(\"\\nEnter the task: \").strip()
            if task:
                app.add_todo(task)
                print(f\"Added: {task}\")
            else:
                print(\"Task cannot be empty!\")
                
        elif choice == \"2\":
            todos = app.list_todos()
            print_todos(todos)
            
        elif choice == \"3\":
            todos = app.list_todos()
            if not todos:
                print(\"\\nNo todos to mark as completed!\")
                continue
                
            print_todos(todos)
            try:
                todo_id = int(input(\"Enter the ID of the todo to mark as completed: \"))
                if app.mark_completed(todo_id):
                    print(f\"Todo {todo_id} marked as completed!\")
                else:
                    print(f\"Todo with ID {todo_id} not found!\")
            except ValueError:
                print(\"Please enter a valid ID number!\")
                
        elif choice == \"4\":
            todos = app.list_todos()
            if not todos:
                print(\"\\nNo todos to delete!\")
                continue
                
            print_todos(todos)
            try:
                todo_id = int(input(\"Enter the ID of the todo to delete: \"))
                if app.delete_todo(todo_id):
                    print(f\"Todo {todo_id} deleted!\")
                else:
                    print(f\"Todo with ID {todo_id} not found!\")
            except ValueError:
                print(\"Please enter a valid ID number!\")
                
        elif choice == \"5\":
            print(\"\\nGoodbye! Thanks for using the Todo App!\")
            break
            
        else:
            print(\"\\nInvalid choice! Please enter a number between 1-5.\")


if __name__ == \"__main__\":
    main()