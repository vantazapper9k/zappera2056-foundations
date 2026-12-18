import bisect
logs = [
    {"endpoint": "/login", "status": 200, "duration_ms": 45},
    {"endpoint": "/infer", "status": 500, "duration_ms": 1200},
    {"endpoint": "/health", "status": 200, "duration_ms": 5},
    {"endpoint": "/embed", "status": 500, "duration_ms": 800},
]

def get_slowest_endpoints(logs):
    sorted_logs=sorted(logs, key=lambda log: log["duration_ms"], reverse=True)
    endpoints=[]
    for log in sorted_logs:
        endpoints.append(log["endpoint"])
    return endpoints

def find_log_position(sorted_items, target_item):
    index=bisect.bisect_left(sorted_items, target_item)
    return index

if __name__ == "__main__":
    assert get_slowest_endpoints(logs) == ["/infer", "/embed", "/login", "/health"]
    assert len(logs) == 4  # 원본 유지 확인

    times = [10, 30, 50, 70, 90]
    assert find_log_position(times, 50) == 2
    print("LOG ANALYZER PASSED!")
    