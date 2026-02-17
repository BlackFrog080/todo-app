todos = []

def add_todo(task):
    todos.append(task)
    print(f"Dodano: {task}")

def list_todos():
    if not todos:
        print("Brak zadań")
    for i, task in enumerate(todos, 1):
        print(f"{i}. {task}")

def remove_todo(index):
    if 0 <= index < len(todos):
        removed = todos.pop(index)
        print(f"Usunięto: {removed}")

def complete_todo(index):
    if 0 <= index < len(todos):
        todos[index] = f"[DONE] {todos[index]}"
        print(f"Oznaczono jako wykonane: {todos[index]}")
    else:
        print("Nieprawidłowy indeks")

if __name__ == "__main__":
    add_todo("Nauczyć się Git")
    add_todo("Zrobić projekt")
    list_todos()
    complete_todo(0)
    list_todos()
    remove_todo(1)
    list_todos()