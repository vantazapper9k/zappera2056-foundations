import heapq
alerts = [
    {"code": "DISK_WARN", "severity": 2},
    {"code": "DB_DOWN", "severity": 1},
    {"code": "API_SLOW", "severity": 2},
    {"code": "GPU_OOM", "severity": 1},
]

def process_alerts(alerts):
    priority_heap=[]
    code_list=[]
    for order, alert in enumerate(alerts):
        heapq.heappush(priority_heap, (alert["severity"], order, alert))
    while priority_heap:
        severity, insertion_order, alert=heapq.heappop(priority_heap)
        code_list.append(alert["code"])
    return code_list

if __name__ == "__main__":
    assert process_alerts(alerts) == ["DB_DOWN", "GPU_OOM", "DISK_WARN", "API_SLOW"]
    assert process_alerts([]) == []
    assert len(alerts) == 4
    print("ALERT ROUTER PASSED!")
