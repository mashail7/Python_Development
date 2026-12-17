def grocery_store(**kwargs):
    sorted_receipt = sorted(kwargs.items(), key=lambda x: (-x[1], -len(x[0]), x[0]))
    return "\n".join(f"{product}: {quantity}" for product, quantity in sorted_receipt)

print(grocery_store(
bread=5,
pasta=12,
eggs=12,
))