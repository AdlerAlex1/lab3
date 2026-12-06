class CatalogError(Exception):
    """Базовое исключение каталога."""
    pass


class InvalidEntityError(CatalogError):
    """Ошибка создания некорректной сущности."""
    pass


class DuplicateIDError(CatalogError):
    """Объект с таким ID уже существует."""
    pass


class ItemNotFoundError(CatalogError):
    """Объект не найден."""
    pass


class UnsupportedVersionError(CatalogError):
    """Неподдерживаемая версия JSON."""
    pass


class CorruptedFileError(CatalogError):
    """Повреждённый файл каталога."""
    pass
