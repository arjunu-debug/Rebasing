TASKS = ["Review the demo", "Try a local rebase"]

TASK_LABEL = "Search result"


def format_task(task):
    return f"{TASK_LABEL}: {task}"


def list_tasks(tasks):
    return "\n".join(format_task(task) for task in tasks)


def search_tasks(tasks, query):
    needle = query.strip().casefold()
    if not needle:
        return []
    return [task for task in tasks if needle in task.casefold()]


if __name__ == "__main__":
    print(list_tasks(TASKS))
