from collections import deque
tasks = [
    {"id": 101, "action": "summarize", "status": "queued"},
    {"id": 102, "action": "translate", "status": "queued"},
    {"id": 103, "action": "classify", "status": "queued"}
]

def process_task(task):
    if task["id"]==102:
        raise RuntimeError("intentional failure on task 102")
    return f"{task["action"]}_ok"
        
        

def run_worker(tasks):
    queue=deque(tasks)
    results=[]
    while queue:
        task=queue.popleft()
        task["status"]="running"
        try:
            output=process_task(task)
            task["status"]="completed"
            task["result"]=output
            print(f"Task {task["id"]} completed")
        except RuntimeError as error:
            task["status"]="failed"
            task["error"]=str(error)
            print(f"Task {task["id"]} failed")
        results.append(task)
    return results

if __name__ == "__main__":
    # 빈 입력 검증 (조건 9번)
    assert run_worker([]) == []

    # 실제 3개 작업 실행
    final_results = run_worker(tasks)

    completed_cnt = sum(1 for t in final_results if t["status"] == "completed")
    failed_cnt = sum(1 for t in final_results if t["status"] == "failed")

    print()
    print(f"Completed: {completed_cnt}")
    print(f"Failed: {failed_cnt}")
    print("Remaining: 0")