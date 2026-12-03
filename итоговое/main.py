from Product import Product
from Cart import Cart
from SortAlgorithms import SortAlgorithms


# ===== Работа с каталогом (модуль 01 из ТЗ) =====

def print_catalog(catalog):
    if not catalog:
        print("Каталог пуст.")
        return
    print("\n=== КАТАЛОГ ===")
    for i, p in enumerate(catalog, 1):
        print(f"{i}. {p.name} | {p.category} | {p.price} руб. | "
              f"{p.weight} кг | {p.description}")
    print()


def add_to_catalog(catalog):
    """Добавление товара в каталог с вводом данных пользователем."""
    print("\n--- Добавление товара в каталог ---")
    name = input("Название: ").strip()
    category = input("Категория: ").strip()
    if not name or not category:
        print("Ошибка: название и категория не могут быть пустыми.")
        return
    try:
        price = float(input("Цена (руб.): "))
        weight = float(input("Вес (кг): "))
    except ValueError:
        print("Ошибка: цена и вес должны быть числами.")
        return
    if price < 0 or weight < 0:
        print("Ошибка: цена и вес не могут быть отрицательными.")
        return
    description = input("Описание (можно пропустить): ").strip()

    catalog.append(Product(name, category, price, weight, description))
    print(f"Товар '{name}' добавлен в каталог.")


def edit_catalog_product(catalog):
    """Редактирование товара каталога по номеру."""
    if not catalog:
        print("Каталог пуст.")
        return
    print_catalog(catalog)
    try:
        num = int(input("Номер товара для редактирования: "))
    except ValueError:
        print("Ошибка: нужен номер товара.")
        return
    if not 1 <= num <= len(catalog):
        print("Ошибка: нет товара с таким номером.")
        return

    product = catalog[num - 1]
    print(f"Редактируем: {product.name}")
    print("Введите новые значения (Enter — оставить как есть):")

    name = input(f"Название [{product.name}]: ").strip()
    category = input(f"Категория [{product.category}]: ").strip()
    price = input(f"Цена [{product.price}]: ").strip()
    weight = input(f"Вес [{product.weight}]: ").strip()
    description = input(f"Описание [{product.description}]: ").strip()

    if name:
        product.name = name
    if category:
        product.category = category
    if price:
        try:
            product.price = float(price)
        except ValueError:
            print("Цена не изменилась: введено не число.")
    if weight:
        try:
            product.weight = float(weight)
        except ValueError:
            print("Вес не изменился: введено не число.")
    if description:
        product.description = description

    print("Товар обновлён.")


# ===== Сортировка корзины (модуль 03 из ТЗ) =====

ALGORITHMS = {
    "1": ("Пузырьковая (Bubble Sort)", SortAlgorithms.bubble_sort),
    "2": ("Вставками (Insertion Sort)", SortAlgorithms.insertion_sort),
    "3": ("Быстрая (Quick Sort)", SortAlgorithms.quick_sort),
    "4": ("Слиянием (Merge Sort)", SortAlgorithms.merge_sort),
}

KEYS = {"1": "price", "2": "weight", "3": "category"}


def sort_cart_menu(cart):
    """Выбор алгоритма, критерия и порядка сортировки пользователем."""
    if not cart.items:
        print("Корзина пуста — сортировать нечего.")
        return

    print("\n--- Выбор сортировки ---")
    print("Алгоритм:")
    for key, (name, _) in ALGORITHMS.items():
        print(f"  {key} — {name}")
    print("Критерий: 1 — цена, 2 — вес, 3 — категория")
    print("Порядок: 1 — возрастание, 2 — убывание")

    alg = input("Алгоритм: ").strip()
    crit = input("Критерий: ").strip()
    order = input("Порядок: ").strip()

    if alg not in ALGORITHMS:
        print("Ошибка: нет такого алгоритма.")
        return
    if crit not in KEYS:
        print("Ошибка: нет такого критерия.")
        return

    reverse = (order == "2")
    sort_func = ALGORITHMS[alg][1]

    cart.items = sort_func(cart.items, key=KEYS[crit], reverse=reverse)
    print(f"Корзина отсортирована: {ALGORITHMS[alg][0]}, "
          f"критерий — {KEYS[crit]}.")
    cart.show_contents()


# ===== Главный цикл (модуль 04 из ТЗ) =====

def main():
    catalog = [
        Product("Ноутбук IdeaPad 3", "Электроника", 45990, 2.1, "15.6\", Ryzen 5"),
        Product("Мышь беспроводная", "Аксессуары", 1290, 0.09, "1000 dpi"),
        Product("Кружка керамическая", "Дом и кухня", 450, 0.35, "350 мл"),
        Product("Клавиатура механическая", "Аксессуары", 6490, 0.9, "RGB-подсветка"),
        Product("Смартфон Pro Max", "Электроника", 89990, 0.25, "128 ГБ"),
    ]
    cart = Cart()

    MENU = """
=== СИМУЛЯТОР МАГАЗИНА ===
1 — Показать каталог
2 — Добавить товар в каталог
3 — Редактировать товар каталога
4 — Купить товар (добавить в корзину)
5 — Удалить товар из корзины
6 — Показать корзину
7 — Сортировать корзину
0 — Выход (итоговая стоимость)
"""

    while True:
        print(MENU)
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            print_catalog(catalog)

        elif choice == "2":
            add_to_catalog(catalog)

        elif choice == "3":
            edit_catalog_product(catalog)

        elif choice == "4":
            if not catalog:
                print("Каталог пуст.")
                continue
            print_catalog(catalog)
            try:
                num = int(input("Номер товара для покупки: "))
            except ValueError:
                print("Ошибка: нужен номер товара.")
                continue
            if 1 <= num <= len(catalog):
                cart.add_item(catalog[num - 1])
            else:
                print("Ошибка: нет товара с таким номером.")

        elif choice == "5":
            if not cart.items:
                print("Корзина пуста.")
                continue
            name = input("Название товара для удаления: ").strip()
            cart.remove_item(name)

        elif choice == "6":
            cart.show_contents()

        elif choice == "7":
            sort_cart_menu(cart)

        elif choice == "0":
            print("\n=== ИТОГОВЫЙ ЧЕК ===")
            cart.show_contents()
            print("Спасибо за покупку!")
            break

        else:
            print("Нет такого пункта меню, попробуйте ещё раз.")


if __name__ == "__main__":
    main()