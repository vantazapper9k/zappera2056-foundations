def linear_search(numbers, target):
    for current_index, value in enumerate(numbers):
        if value==target:
            return current_index
    return -1
assert linear_search([40, 10, 20], 10) == 1
assert linear_search([5, 5, 5], 5) == 0
assert linear_search([], 10) == -1
assert linear_search([10], 20) == -1