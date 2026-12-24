import pytest
from string_utils import StringUtils


string_utils = StringUtils()


#  capitalize - делает первую букву заглавной и возвращает этот же текст

@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("python", "Python"),
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("123abc", "123abc"),
    ("", ""),
    ("   ", "   "),
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


#  trim - удаляет пробелы в начале, если они есть

@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("   skypro", "skypro"),        # пробелы в начале удаляются
    ("привет", "привет"),           # пробелов нет — строка не меняется
    ("  pytest rules", "pytest rules"),
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("", ""),
    (" ", ""),
    ("skypro   ", "skypro   "),     # хвостовые пробелы остаются — метод чистит только начало
])
def test_trim_negative(input_str, expected):
    assert string_utils.trim(input_str) == expected


#  contains - Возвращает `True`, если строка содержит искомый символ и `False` - если нет

@pytest.mark.positive
@pytest.mark.parametrize("input_str, symbol, expected", [
    ("SkyPro", "S", True),          # символ в начале
    ("SkyPro", "o", True),          # символ в конце
    ("12345", "3", True),           # числа как строка
])
def test_contains_positive(input_str, symbol, expected):
    assert string_utils.contains(input_str, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, symbol, expected", [
    ("SkyPro", "X", False),         # символа нет в строке
    ("", "S", False),               # пустая строка ничего не содержит
])
def test_contains_negative(input_str, symbol, expected):
    assert string_utils.contains(input_str, symbol) == expected


#  delete_symbol - удаляет все вхождения символа из строки

@pytest.mark.positive
@pytest.mark.parametrize("input_str, symbol, expected", [
    ("SkyPro", "k", "SyPro"),           # один символ
    ("banana", "a", "bnn"),             # удаляются ВСЕ вхождения
    ("SkyPro", "Pro", "Sky"),           # подстрока целиком
])
def test_delete_symbol_positive(input_str, symbol, expected):
    assert string_utils.delete_symbol(input_str, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, symbol, expected", [
    ("SkyPro", "xyz", "SkyPro"),        # символа нет — строка без изменений
    ("", "a", ""),                      # пустая строка
])
def test_delete_symbol_negative(input_str, symbol, expected):
    assert string_utils.delete_symbol(input_str, symbol) == expected
