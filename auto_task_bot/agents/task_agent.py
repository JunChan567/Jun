class TaskAgent:
    def __init__(self, name):
        self.name = name

    def execute_task(self, task):
        print(f"{self.name} is executing: {task}")
