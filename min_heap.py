def heap_push(heap, value):
    # 1. 리스트 맨 마지막에 새 값 추가
    heap.append(value)
    current_index = len(heap) - 1

    # 2. 루트(0번)에 도달할 때까지 부모와 비교하며 위로 올림 (Sift-up)
    while current_index > 0:
        parent_index = (current_index - 1) // 2
        if heap[current_index] < heap[parent_index]:
            heap[current_index], heap[parent_index] = heap[parent_index], heap[current_index]
            current_index = parent_index
        else:
            break

def heap_pop(heap):
    if not heap:
        return None
    if len(heap) == 1:
        return heap.pop()

    # 1. 가장 작은 루트 값을 따로 저장하고, 맨 끝 값을 루트로 올림
    root_value = heap[0]
    heap[0] = heap.pop()

    current_index = 0
    heap_size = len(heap)

    # 2. 두 자식 중 더 작은 자식과 비교하며 아래로 내림 (Sift-down)
    while True:
        left_child_index = 2 * current_index + 1
        right_child_index = 2 * current_index + 2
        smallest_index = current_index

        if left_child_index < heap_size and heap[left_child_index] < heap[smallest_index]:
            smallest_index = left_child_index
        if right_child_index < heap_size and heap[right_child_index] < heap[smallest_index]:
            smallest_index = right_child_index

        if smallest_index != current_index:
            heap[current_index], heap[smallest_index] = heap[smallest_index], heap[current_index]
            current_index = smallest_index
        else:
            break

    return root_value

def heap_peek(heap):
    if not heap:
        return None
    return heap[0]

if __name__ == "__main__":
    heap = []
    for value in [40,10,30,5,20,5]:
        heap_push(heap, value)

    assert heap_peek(heap) == 5

    result = []
    while heap:
        result.append(heap_pop(heap))

    assert result == [5, 5, 10, 20, 30, 40]
    assert heap_pop(heap) is None
    print("MIN HEAP PASSED")
