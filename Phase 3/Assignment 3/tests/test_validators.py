
from utils.validators import (
    validate_name,
    validate_phone,
    validate_email
)

# Name tests
def test_valid_name():
    assert validate_name("Hamza Ikram") is True

def test_empty_name():
    assert validate_name("") is False

def test_whitespace_name():
    assert validate_name("   ") is False

# Phone tests
def test_valid_local_phone():
    assert validate_phone("03001234567") is True

def test_valid_international_phone():
    assert validate_phone("+923001234567") is True

def test_invalid_phone_length():
    assert validate_phone("0300123") is False

def test_invalid_phone_characters():
    assert validate_phone("0300ABC4567") is False

def test_empty_phone():
    assert validate_phone("") is False

# Email tests
def test_valid_email():
    assert validate_email("hamza@gmail.com") is True

def test_invalid_email_without_at():
    assert validate_email("hamzagmail.com") is False

def test_invalid_email_without_domain():
    assert validate_email("hamza@") is False

def test_empty_email():
    assert validate_email("") is True