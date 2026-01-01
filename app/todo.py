from app.storage import load_todos, save_todos


def add_task(title):
    todos = load_todos()
    todos.append({
        "id": len(todos) + 1,
        "title": title,
        "done": False
    })
    save_todos(todos)


def list_tasks():
    return load_todos()


def complete_task(task_id):
    todos = load_todos()
    for t in todos:
        if t["id"] == task_id:
            t["done"] = True
    save_todos(todos)


def delete_task(task_id):
    todos = load_todos()
    todos = [t for t in todos if t["id"] != task_id]
    save_todos(todos)
