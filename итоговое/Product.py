class Product:
    def __init__(self, name, category, price, weight, description=""):
        self.name = name
        self.category = category
        self.price = price
        self.weight = weight
        self.description = description

    def __repr__(self):
        return f"{self.name} ({self.category}) - {self.price} руб."
