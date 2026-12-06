from .exceptions import DuplicateIDError, ItemNotFoundError


class AviationCatalog:
    def __init__(self):
        self._items = {}

    def add(self, item): #Добавляет авиационную деталь в каталог
        if item.item_id in self._items:
            raise DuplicateIDError(
                f"Деталь с ID {item.item_id} уже существует"
            )

        self._items[item.item_id] = item

    def get(self, item_id): #Возвращает деталь по ID."""
        if item_id not in self._items:
            raise ItemNotFoundError(
                f"Деталь с ID {item_id} не найдена"
            )

        return self._items[item_id]

    def remove(self, item_id): #Удаляет деталь по ID
        if item_id not in self._items:
            raise ItemNotFoundError(
                f"Невозможно удалить: ID {item_id} не найден"
            )

        del self._items[item_id]

    def find_by_category(self, category): #Ищет детали по категории
        return [
            item for item in self._items.values()
            if item.category.casefold() == category.casefold()
        ]

    def find_by_name(self, query): #Ищет детали по части названия
        query = query.casefold()

        return [
            item for item in self._items.values()
            if query in item.name.casefold()
        ]

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        # Порядок соответствует порядку добавления объектов.
        return iter(tuple(self._items.values()))

    def __contains__(self, item_id):
        return item_id in self._items

    def _replace_all(self, items): #Заменяет содержимое каталога после успешной загрузки
        self._items = {
            item.item_id: item for item in items
        }
