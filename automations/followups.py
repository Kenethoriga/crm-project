def route_task(task, owner_map):
    department = task.get("department")
    return owner_map.get(department, "Operations Manager")
