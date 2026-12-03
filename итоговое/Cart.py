class Cart:
    def __init__(self):
        self.items = [] 

    def add_item(self, product):
        """Добавляет товар в корзину."""
        self.items.append(product)
        print(f"[Корзина] Добавлен: {product.name}")

    def remove_item(self, product_name):
        """Удаляет товар по названию (первый найденный)."""
        for i, item in enumerate(self.items):
            if item.name == product_name:
                removed = self.items.pop(i)
                print(f"[Корзина] Удалён: {removed.name}")
                return True
        print(f"[Корзина] Товар '{product_name}' не найден")
        return False

    def get_total_cost(self):
        """Подсчёт общей стоимости товаров в корзине."""
        return sum(item.price for item in self.items)

    def get_total_weight(self):
        return sum(item.weight for item in self.items)

    def show_contents(self):
        if not self.items:
            print("Корзина пуста.")
            return
        print("\n--- СОДЕРЖИМОЕ КОРЗИНЫ ---")
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.name} | {item.category} | "
                  f"{item.price} руб. | {item.weight} кг")
        print("---------------------------")
        print(f"Итого товаров: {len(self.items)}")
        print(f"Общая стоимость: {self.get_total_cost()} руб.")
        print(f"Общий вес: {self.get_total_weight():.2f} кг")
        print("---------------------------\n")