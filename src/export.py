def to_csv(inventory):
    return "\n".join(f"{n},{q}" for n, q in inventory.items.items())
