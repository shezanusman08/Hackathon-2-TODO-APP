# CLI To-Do Application – Specifications

## Overview
A command-line based To-Do application built using Python.  
Designed for simplicity, reliability, and offline usage.

## Features
- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Persistent storage using JSON
- Clean CLI interface

## Tech Stack
- Python 3.10+
- argparse (CLI parsing)
- rich (colored output)
- JSON file storage

## Project Structure
- app/main.py → CLI entry
- app/todo.py → business logic
- app/storage.py → data persistence
- data/todos.json → task storage

## Usage
```bash
python app/main.py add "Task name"
python app/main.py list
python app/main.py done <id>
python app/main.py delete <id>
