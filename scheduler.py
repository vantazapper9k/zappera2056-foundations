import heapq

tasks = [
    {"id": 101, "priority": 3},
    {"id": 102, "priority": 1},
    {"id": 103, "priority": 2},
    {"id": 104, "priority": 1},
    {"id": 105, "priority": 3}
]

def schedule_tasks(tasks):
    priority_heap=[]
    ordered_ids=[]
    for insertion_order, task in enumerate(tasks):
        heapq.heappush(priority_heap, (task["priority"], insertion_order, task))
    while priority_heap:
        priority, insertion_order, task=heapq.heappop(priority_heap)
        ordered_ids.append(task["id"])
    return ordered_ids

assert schedule_tasks(tasks) == [102, 104, 103, 101, 105]
assert schedule_tasks([{"id": 999, "priority": 1}, {"id": 100, "priority": 1}]) == [999, 100]            