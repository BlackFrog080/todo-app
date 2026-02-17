todos = []

def add_todo(task):
    todos.append(task)
    print(f"Dodano: {task}")

def list_todos():
    if not todos:
        print("Brak zadań")
    for i, task in enumerate(todos, 1):
        print(f"{i}. {task}")

if __name__ == "__main__":
    add_todo("Nauczyć się Git")
    list_todos()