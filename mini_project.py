def add_task(task_list, task_name):
    return [*task_list, {"name": task_name, "completed": False}]

def list_pending(task_list):
    return list(filter(lambda task: not task["completed"], task_list))

def complete_all(task_list):
    return list(map(lambda task: {**task, "completed": True}, task_list))

def search_tasks(task_list, keyword):
    return list(filter(lambda task: keyword.lower() in task["name"].lower(), task_list))

# Sample Workflow
tasks = []
tasks = add_task(tasks, "Buy groceries")
tasks = add_task(tasks, "Finish assignment")
tasks = add_task(tasks, "Call friend")

# List incomplete tasks
print("Pending Tasks:", list_pending(tasks))

# Mark all tasks as complete
tasks = complete_all(tasks)

# Search tasks with keyword "call"
print("Search Result:", search_tasks(tasks, "call"))
