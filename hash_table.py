table=[[] for _ in range(5)]

def hash_index(key, capacity):
    if capacity<=0:
        raise ValueError("capacity must be positive")
    return key % capacity

def put(table, key, value):
    bucket_index=hash_index(key, len(table))
    bucket=table[bucket_index]
    for item_index, (stored_key, stored_value) in enumerate(bucket):
        if stored_key==key:
            bucket[item_index]=(key, value)
            return
    bucket.append((key, value))

def get(table, key):
    bucket_index=hash_index(key, len(table))
    bucket=table[bucket_index]
    for stored_key, stored_value in bucket:
        if stored_key==key:
            return stored_value
    return None

def remove(table, key):
    bucket_index=hash_index(key, len(table))
    bucket=table[bucket_index]
    for item_index, (stored_key, stored_value) in enumerate(bucket):
        if stored_key==key:
            bucket.pop(item_index)
            return True
    return False   
put(table, 101, "A")
put(table, 106, "B")
put(table, 111, "C")

assert len(table[1]) == 3

put(table, 101, "UPDATED")

assert get(table, 101) == "UPDATED"
assert len(table[1]) == 3

assert remove(table, 106) is True
assert remove(table, 106) is False
assert get(table, 111) == "C"
assert get(table, 999) is None