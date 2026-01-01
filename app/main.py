from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from app.todo import add_task, list_tasks, complete_task, delete_task

console = Console()


def show_menu():
    console.print(Panel.fit(
        "[bold cyan]📝 TO-DO MANAGER[/bold cyan]\n\n"
        "1️⃣  Add Task\n"
        "2️⃣  View Tasks\n"
        "3️⃣  Mark Task Completed\n"
        "4️⃣  Delete Task\n"
        "5️⃣  Exit",
        title="Main Menu"
    ))


def view_tasks():
    tasks = list_tasks()

    table = Table(title="Your Tasks")
    table.add_column("ID", justify="center")
    table.add_column("Task")
    table.add_column("Status", justify="center")

    for t in tasks:
        status = "✅ Done" if t["done"] else "❌ Pending"
        table.add_row(str(t["id"]), t["title"], status)

    console.print(table)


def main():
    while True:
        show_menu()
        choice = console.input("\n👉 [bold yellow]Select option[/bold yellow]: ")

        if choice == "1":
            title = console.input("🆕 Enter task title: ")
            add_task(title)
            console.print("[green]✔ Task added successfully[/green]\n")

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            task_id = int(console.input("✅ Enter task ID to complete: "))
            complete_task(task_id)
            console.print("[blue]✔ Task marked as completed[/blue]\n")

        elif choice == "4":
            task_id = int(console.input("🗑️ Enter task ID to delete: "))
            delete_task(task_id)
            console.p



if __name__ == "__main__":
    main()