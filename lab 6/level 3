def find_order(orders, order_id):
    order = next(
        (order for order in orders if order["id"] == order_id),
        None
    )

    return OptionalBox(order)

result = find_order(orders, 2)

print(result.value)

result = find_order(orders, 2).map(lambda order: order["total"])

print(result.value)
