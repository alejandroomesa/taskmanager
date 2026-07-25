# clase para modelar cada una de las tareas
class Task:
    def __init__(self, id, description, completed=False):
        self.id = id
        self.description = description
        self.completed = completed

# imprime el contenido de nuestra clase y acciones concretas definidas
    def __str__(self):
        status = "completed" if self.completed else "not completed"
        return f"Task {self.id}: {self.description} [{status}]"


class TaskManager:
    def __init__(self):
        self._tasks = []
        self._next_id = 1 # Aqui se inicializa el id de la tarea

    # Agrega una nueva tarea a la lista de tareas con un id unico superior y una descripcion
    def add_task(self, description):
        task = Task(self._next_id, description)
        self._tasks.append(task)
        self._next_id += 1
        print(f"Task added: {task}")

    def list_tasks(self):
        if not self._tasks:
            print("No tasks available.")
        else:
            for task in self._tasks:
                print(task)

    def complete_task(self, id):
        for task in self._tasks:
            if task.id == id:
                task.completed = True
                print(f"Task completed: {task}")
                return
        print(f"No task found with id {id}")

    def delete_task(self, id):
        for task in self._tasks:
            if task.id == id:
                self._tasks.remove(task)
                print(f"Task deleted: {task}")
                return
        print(f"No task found with id {id}")

