
import json
import pytest

from aviation_catalog import (
    AviationPart,
    AviationCatalog,
    save_catalog,
    load_catalog,
    InvalidEntityError,
    DuplicateIDError,
    ItemNotFoundError,
    UnsupportedVersionError,
    CorruptedFileError
)


# Создание тестовой детали
def create_part(item_id="A001", name="Турбина",
                category="Двигатель"):
    return AviationPart(
        item_id=item_id,
        name=name,
        category=category,
        year=2022,
        manufacturer="AeroTech",
        weight=125.5
    )


# 1. Проверка создания правильной сущности
def test_valid_entity():
    part = create_part()
    assert part.name == "Турбина"
    assert part.item_id == "A001"


# 2. Проверка создания неправильной сущности
def test_invalid_entity():
    with pytest.raises(InvalidEntityError):
        create_part(name="")


# 3. Добавление и получение детали
def test_add_and_get():
    catalog = AviationCatalog()
    part = create_part()

    catalog.add(part)

    assert catalog.get("A001") == part
    assert len(catalog) == 1


# 4. Получение несуществующей детали
def test_get_missing():
    catalog = AviationCatalog()

    with pytest.raises(ItemNotFoundError):
        catalog.get("UNKNOWN")


# 5. Удаление детали
def test_remove():
    catalog = AviationCatalog()
    catalog.add(create_part())

    catalog.remove("A001")

    assert len(catalog) == 0


# 6. Удаление несуществующей детали
def test_remove_missing():
    catalog = AviationCatalog()

    with pytest.raises(ItemNotFoundError):
        catalog.remove("UNKNOWN")


# 7. Проверка дубликатов ID
def test_duplicate_id():
    catalog = AviationCatalog()

    catalog.add(create_part())

    with pytest.raises(DuplicateIDError):
        catalog.add(create_part(name="Шасси"))


# 8. Поиск по категории
def test_find_by_category():
    catalog = AviationCatalog()
    catalog.add(create_part())

    result = catalog.find_by_category("двигатель")

    assert len(result) == 1
    assert result[0].name == "Турбина"


# 9. Поиск по названию
def test_find_by_name():
    catalog = AviationCatalog()
    catalog.add(create_part())

    result = catalog.find_by_name("ТУРБ")

    assert len(result) == 1
    assert result[0].name == "Турбина"


# 10. Проверка порядка итерации
def test_iteration_order():
    catalog = AviationCatalog()

    catalog.add(create_part("A001", "Турбина"))
    catalog.add(create_part("A002", "Шасси"))
    catalog.add(create_part("A003", "Насос"))

    ids = [item.item_id for item in catalog]

    assert ids == ["A001", "A002", "A003"]


# 11. Проверка оператора in
def test_contains():
    catalog = AviationCatalog()
    catalog.add(create_part())

    assert "A001" in catalog
    assert "A002" not in catalog


# 12. Сохранение и загрузка JSON
def test_json_round_trip(tmp_path):
    catalog = AviationCatalog()
    catalog.add(create_part())

    filename = tmp_path / "data.json"

    save_catalog(catalog, filename)

    new_catalog = AviationCatalog()
    load_catalog(new_catalog, filename)

    assert len(new_catalog) == 1
    assert new_catalog.get("A001").name == "Турбина"


# 13. Проверка повреждённого JSON
def test_corrupted_json(tmp_path):
    filename = tmp_path / "broken.json"
    filename.write_text("{invalid json", encoding="utf-8")

    catalog = AviationCatalog()

    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, filename)


# 14. Проверка неизвестной версии JSON
def test_unknown_version(tmp_path):
    filename = tmp_path / "version.json"

    data = {
        "format_version": 999,
        "items": []
    }

    filename.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    catalog = AviationCatalog()

    with pytest.raises(UnsupportedVersionError):
        load_catalog(catalog, filename)


# 15. Проверка отсутствия частичной загрузки
def test_no_partial_changes(tmp_path):
    catalog = AviationCatalog()
    catalog.add(create_part("OLD", "Старая деталь"))

    filename = tmp_path / "broken_data.json"

    data = {
        "format_version": 1,
        "items": [
            {
                "item_id": "NEW1",
                "name": "Новая турбина",
                "category": "Двигатель",
                "year": 2022,
                "manufacturer": "AeroTech",
                "weight": 100
            },
            {
                "item_id": "NEW2",
                "name": "",
                "category": "Двигатель",
                "year": 2022,
                "manufacturer": "AeroTech",
                "weight": 100
            }
        ]
    }

    filename.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, filename)

    assert len(catalog) == 1
    assert "OLD" in catalog
    assert "NEW1" not in catalog
    assert "NEW2" not in catalog
