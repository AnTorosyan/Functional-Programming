from functools import partial

filter_by_category = partial(
    lambda key, value, items: [
        item for item in items if item.get(key) == value
    ],
    "category"
)

filter_fruits = partial(filter_by_category, "fruit")

items = [
    {"name": "apple", "category": "fruit"},
    {"name": "carrot", "category": "vegetable"},
    {"name": "banana", "category": "fruit"}
]

print(filter_fruits(items))
