from dataclasses import dataclass
from datetime import datetime

from .exceptions import InvalidEntityError


@dataclass
class AviationPart:
    item_id: str
    name: str
    category: str
    year: int
    manufacturer: str
    weight: float

    def __post_init__(self):
        if not isinstance(self.item_id, str) or not self.item_id.strip():
            raise InvalidEntityError("ID не может быть пустым")

        if not isinstance(self.name, str) or not self.name.strip():
            raise InvalidEntityError("Название не может быть пустым")

        if not isinstance(self.category, str) or not self.category.strip():
            raise InvalidEntityError("Категория не может быть пустой")

        if type(self.year) is not int or not 1900 <= self.year <= datetime.now().year:
            raise InvalidEntityError("Некорректный год выпуска")

        if not isinstance(self.manufacturer, str) or not self.manufacturer.strip():
            raise InvalidEntityError("Производитель не указан")

        if isinstance(self.weight, bool) or not isinstance(self.weight, (int, float)):
            raise InvalidEntityError("Масса должна быть числом")

        if self.weight <= 0:
            raise InvalidEntityError("Масса должна быть положительной")
        if self.weight > 1_000_000:
            raise InvalidEntityError("Масса слишком велика")

        # Нормализация строк
        self.item_id = self.item_id.strip()
        self.name = self.name.strip()
        self.category = self.category.strip()
        self.manufacturer = self.manufacturer.strip()
        self.weight = float(self.weight)
