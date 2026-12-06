
from aviation_catalog import (
    AviationPart,
    AviationCatalog,
    save_catalog,
    load_catalog,
    CatalogError,
    InvalidEntityError,
    DuplicateIDError,
)

FILENAME = "data.json"


def input_text(prompt): #Запрашивает непустую строку
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Ошибка: поле не должно быть пустым. Попробуйте ещё раз.")


def input_year():#Запрашивает и проверяет год выпуска
    while True:
        try:
            year = int(input("Введите год выпуска: "))

            if 1900 <= year <= 2026:
                return year

            print("Ошибка: год должен быть от 1900 до 2026.")

        except ValueError:
            print("Ошибка: введите целое число.")


def input_weight():
    """Запрашивает и проверяет вес."""
    while True:
        try:
            weight = float(input("Введите вес(кг): ").replace(",", "."))

            if weight > 0:
                return weight

            print("Ошибка: вес должен быть больше нуля.")

        except ValueError:
            print("Ошибка: введите число, например 125.5.")


def add_part(catalog):
    """Вводит новую деталь и добавляет её в каталог."""

    print("\n--- Добавление детали ---")

    item_id = input_text("Введите ID: ")
    name = input_text("Введите название: ")
    category = input_text("Введите категорию: ")
    year = input_year()
    manufacturer = input_text("Введите производителя: ")
    weight = input_weight()

    try:
        part = AviationPart(
            item_id=item_id,
            name=name,
            category=category,
            year=year,
            manufacturer=manufacturer,
            weight=weight
        )

        catalog.add(part)
        print("\nДеталь успешно добавлена!")

    except (InvalidEntityError, DuplicateIDError) as error:
        print(f"\nНе удалось добавить деталь: {error}")


def show_all(catalog):
    """Показывает все детали каталога."""

    print("\n--- Все детали ---")

    if len(catalog) == 0:
        print("Каталог пуст.")
        return

    for item in catalog:
        print(
            f"ID: {item.item_id} | "
            f"Название: {item.name} | "
            f"Категория: {item.category} | "
            f"Год: {item.year} | "
            f"Производитель: {item.manufacturer} | "
            f"Вес: {item.weight}"
        )


def find_by_id(catalog):
    """Ищет деталь по ID."""

    item_id = input_text("Введите ID детали: ")

    try:
        item = catalog.get(item_id)
        print("\nНайдена деталь:")
        print(item)

    except CatalogError as error:
        print(f"Ошибка: {error}")


def find_by_category(catalog):
    """Ищет детали по категории."""

    category = input_text("Введите категорию: ")
    result = catalog.find_by_category(category)

    if result:
        print("\nНайденные детали:")
        for item in result:
            print(f"{item.item_id} — {item.name}")
    else:
        print("Детали этой категории не найдены.")


def find_by_name(catalog):
    """Ищет детали по названию."""

    name = input_text("Введите название или его часть: ")
    result = catalog.find_by_name(name)

    if result:
        print("\nНайденные детали:")
        for item in result:
            print(f"{item.item_id} — {item.name}")
    else:
        print("Детали не найдены.")


def remove_part(catalog): #Удаляет деталь по ID

    item_id = input_text("Введите ID детали для удаления: ")

    try:
        catalog.remove(item_id)
        print("Деталь успешно удалена.")

    except CatalogError as error:
        print(f"Ошибка: {error}")


def save_data(catalog): #Сохраняет каталог в JSON

    try:
        save_catalog(catalog, FILENAME)
        print(f"Каталог сохранён в файл {FILENAME}.")

    except CatalogError as error:
        print(f"Ошибка сохранения: {error}")


def load_data(catalog):
    """Загружает каталог из JSON."""

    try:
        load_catalog(catalog, FILENAME)
        print(f"Каталог загружен из файла {FILENAME}.")

    except CatalogError as error:
        print(f"Ошибка загрузки: {error}")


def show_menu():

    print("\nАВИАЦИОННЫЙ КАТАЛОГ")
    print("1. Добавить деталь")
    print("2. Показать все детали")
    print("3. Найти деталь по ID")
    print("4. Найти по категории")
    print("5. Найти по названию")
    print("6. Удалить деталь")
    print("7. Сохранить каталог")
    print("8. Загрузить каталог")
    print("0. Выход")


def main(): #Главная функция программы

    catalog = AviationCatalog()

    while True:
        show_menu()
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            add_part(catalog)

        elif choice == "2":
            show_all(catalog)

        elif choice == "3":
            find_by_id(catalog)

        elif choice == "4":
            find_by_category(catalog)

        elif choice == "5":
            find_by_name(catalog)

        elif choice == "6":
            remove_part(catalog)

        elif choice == "7":
            save_data(catalog)

        elif choice == "8":
            load_data(catalog)

        elif choice == "0":
            print("Работа программы завершена.")
            break

        else:
            print("Неизвестная команда. Выберите пункт от 0 до 8.")


if __name__ == "__main__":
    main()
