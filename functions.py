def get_todos(filepath='todos.txt'):
    with open(filepath, 'r') as file_local:
        todos = file_local.readlines()
        return todos


def write_todos(todos, filepath="todos.txt"):
    with open(filepath, "w") as file:
        for todo in todos:
            file.write(todo.strip() + "\n")


