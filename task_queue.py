from collections import deque
from time import perf_counter


def enqueue(queue, item):
    return queue.append(item)

def dequeue(queue):
    if not queue:
        return None
    return queue.popleft()

def front(queue):
    if not queue:
        return None
    return queue[0]

def is_empty(queue):
    return len(queue)==0 

def size(queue):
    return len(queue)

def benchmark_list(n):
    data=list(range(n))
    start=perf_counter()
    while data:
        data.pop(0)
    return perf_counter() - start

def benchmark_deque(n):
    data=deque(range(n))
    start=perf_counter()
    while data:
        data.popleft()
    return perf_counter() = start    

if __name__ == "__main__":
    q = deque()
    enqueue(q, 101)
    enqueue(q, 102)
    enqueue(q, 103)
    assert dequeue(q) == 101
    enqueue(q, 104)
    assert dequeue(q) == 102
    assert dequeue(q) == 103
    assert dequeue(q) == 104
    assert dequeue(q) is None
    assert is_empty(q) is True
    print("DEQUE QUEUE PASSED")