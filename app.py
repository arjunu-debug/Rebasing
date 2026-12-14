TASKS = ["Review the demo", "Try a local rebase"]

TASK_LABEL = "Main task"


def format_task(task):
    return f"{TASK_LABEL}: {task}"


def list_tasks(tasks):
    return "\n".join(format_task(task) for task in tasks)


def task_count(tasks):
    return len(tasks)


if __name__ == "__main__":
    print(list_tasks(TASKS))
