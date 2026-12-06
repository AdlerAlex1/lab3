
import json
from dataclasses import asdict

from .models import AviationPart
from .catalog import AviationCatalog
from .exceptions import (
    CatalogError,
    InvalidEntityError,
    DuplicateIDError,
    UnsupportedVersionError,
    CorruptedFileError,
)


FORMAT_VERSION = 1


def save_catalog(catalog, filename): #Сохраняет каталог в JSON

    data = {
        "format_version": FORMAT_VERSION,
        "items": [
            asdict(item) for item in catalog
        ]
    }

    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )
    except OSError as error:
        raise CorruptedFileError(
            f"Не удалось сохранить файл: {error}"
        ) from error


def load_catalog(catalog, filename):#Загружает каталог из JSON без частичного изменения

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise CorruptedFileError(
                "Корень JSON должен быть объектом"
            )

        if data.get("format_version") != FORMAT_VERSION:
            raise UnsupportedVersionError(
                "Неподдерживаемая версия формата"
            )

        if not isinstance(data.get("items"), list):
            raise CorruptedFileError(
                "Поле items должно быть списком"
            )

        # Сначала создаём временный каталог
        # Основной каталог пока не изменяется
        temporary_catalog = AviationCatalog()

        for record in data["items"]:
            if not isinstance(record, dict):
                raise CorruptedFileError(
                    "Запись детали должна быть объектом"
                )

            item = AviationPart(**record)
            temporary_catalog.add(item)

        # Изменяем основной каталог только после
        # успешной проверки всех записей.
        catalog._replace_all(list(temporary_catalog))

    except UnsupportedVersionError:
        raise

    except (InvalidEntityError, DuplicateIDError) as error:
        raise CorruptedFileError(
            f"Некорректные данные в файле: {error}"
        ) from error

    except CatalogError:
        raise

    except (
        OSError,
        UnicodeError,
        json.JSONDecodeError,
        TypeError,
        ValueError,
        KeyError
    ) as error:
        raise CorruptedFileError(
            f"Ошибка загрузки каталога: {error}"
        ) from error
