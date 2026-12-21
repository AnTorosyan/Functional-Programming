orders = [
    {"id": 1, "total": 1500, "status": "completed"},
    {"id": 2, "total": 2300, "status": "pending"},
    {"id": 3, "total": 900, "status": "completed"},
    {"id": 4, "total": 3200, "status": "cancelled"}
]

totals = list(map(lambda order: order["total"], orders))

print(totals)
