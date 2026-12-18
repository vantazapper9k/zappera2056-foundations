from collections import deque
orders = [
    {"id": 1, "amount": 5000},
    {"id": 2, "amount": -100},
    {"id": 3, "amount": 3000}
]

def validate_order(order):
    if order["amount"]<= 0:
        raise ValueError("invalid amout")
    return f"paid"

def process_orders(orders):
    queue=deque(orders)
    while queue:
        order=queue.popleft()
        try:
            output=validate_order(order)
            order["status"]="ok"
            order["result"]=output
        except ValueError as e:
            order["status"]="rejected"
            order["error"]=str(e)
    return orders

print(process_orders(orders))
