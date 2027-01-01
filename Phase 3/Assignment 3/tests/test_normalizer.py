
from utils.normalizer import normalize_phone


def test_local_number():
    assert normalize_phone("03001234567") == "+923001234567"


def test_international_number():
    assert normalize_phone("+923001234567") == "+923001234567"


def test_number_without_plus():
    assert normalize_phone("923001234567") == "+923001234567"


def test_number_with_hyphen():
    assert normalize_phone("0300-1234567") == "+923001234567"


def test_number_with_spaces():
    assert normalize_phone("0300 1234567") == "+923001234567"


def test_number_with_parentheses():
    assert normalize_phone("(0300)1234567") == "+923001234567"
