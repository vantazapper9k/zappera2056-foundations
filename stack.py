def push(stack, item):
    return stack.append(item)

def pop(stack):
    if not stack:
        return None
    return stack.pop()

def peek(stack):
    if not stack:
        return None
    return stack[-1]

def is_empty(stack):
    if not stack:
        return True

def size(stack):
    return len(stack)

stack = []

push(stack, 101)
push(stack, 102)
push(stack, 103)

assert size(stack) == 3
assert peek(stack) == 103
assert pop(stack) == 103
assert pop(stack) == 102
assert pop(stack) == 101
assert pop(stack) is None
assert is_empty(stack) is True