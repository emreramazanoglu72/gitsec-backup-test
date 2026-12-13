class Inventory:
    def __init__(self):
        self.items = {}

    def add(self, name, quantity):
        self.items[name] = self.items.get(name, 0) + quantity

    def remove(self, name, quantity):
        current = self.items.get(name, 0)
        if quantity > current:
            raise ValueError("not enough stock")
        self.items[name] = current - quantity

    def total(self):
        return sum(self.items.values())

    def search(self, prefix):
        return [n for n in self.items if n.startswith(prefix)]
