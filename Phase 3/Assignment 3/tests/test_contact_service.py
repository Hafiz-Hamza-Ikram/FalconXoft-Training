
import pytest

from services.contact_service import ContactService
from storage.csv_repository import CSVRepository
from exceptions.errors import (
    ContactNotFoundError,
    DuplicateContactError,
    InvalidContactError
)

@pytest.fixture
def contact_service(tmp_path):
    repository = CSVRepository()
    return ContactService(repository, str(tmp_path / "contacts.csv"))

def test_add_contact(contact_service):

    contact = contact_service.add_contact(
        "Hamza Ikram",
        "03001234567",
        "hamza@gmail.com",
        "Jhelum"
    )

    assert contact.name == "Hamza Ikram"
    assert contact.phone == "+923001234567"
    assert contact.email == "hamza@gmail.com"
    assert contact.address == "Jhelum"


def test_add_duplicate_contact(contact_service):

    contact_service.add_contact("Ali", "03001234567")

    with pytest.raises(DuplicateContactError):
        contact_service.add_contact("Ahmed", "+923001234567")


def test_add_contact_with_invalid_name(contact_service):

    with pytest.raises(InvalidContactError):
        contact_service.add_contact("", "03001234567")


def test_add_contact_with_invalid_phone(contact_service):

    with pytest.raises(InvalidContactError):
        contact_service.add_contact("Ali", "12345")


def test_add_contact_with_invalid_email(contact_service):

    with pytest.raises(InvalidContactError):
        contact_service.add_contact("Ali", "03001234567", "invalid-email")


# READ TESTS
def test_get_contact(contact_service):

    contact = contact_service.add_contact("Ali", "03001234567")

    found_contact = contact_service.get_contact(contact.id)

    assert found_contact.id == contact.id
    assert found_contact.name == "Ali"


def test_get_nonexistent_contact(contact_service):

    with pytest.raises(ContactNotFoundError):
        contact_service.get_contact("invalid-id")


def test_get_all_contacts(contact_service):

    contact_service.add_contact("Ali", "03001234567")
    contact_service.add_contact("Ahmed", "03001234568")

    contacts = contact_service.get_all_contacts()

    assert len(contacts) == 2


# UPDATE TESTS

def test_update_contact(contact_service):

    contact = contact_service.add_contact("Ali", "03001234567")

    updated_contact = contact_service.update_contact(
        contact.id,
        name="Ahmed",
        email="ahmed@gmail.com",
        address="Lahore"
    )

    assert updated_contact.name == "Ahmed"
    assert updated_contact.email == "ahmed@gmail.com"
    assert updated_contact.address == "Lahore"


def test_update_contact_phone(contact_service):

    contact = contact_service.add_contact("Ali", "03001234567")

    updated_contact = contact_service.update_contact(
        contact.id,
        phone="03001234568"
    )

    assert updated_contact.phone == "+923001234568"


def test_update_contact_with_duplicate_phone(contact_service):

    contact1 = contact_service.add_contact("Ali", "03001234567")
    contact_service.add_contact("Ahmed", "03001234568")

    with pytest.raises(DuplicateContactError):
        contact_service.update_contact(
            contact1.id,
            phone="03001234568"
        )


def test_update_nonexistent_contact(contact_service):

    with pytest.raises(ContactNotFoundError):
        contact_service.update_contact(
            "invalid-id",
            name="Ahmed"
        )


# DELETE TESTS

def test_delete_contact(contact_service):

    contact = contact_service.add_contact("Ali", "03001234567")

    deleted_contact = contact_service.delete_contact(contact.id)

    assert deleted_contact.id == contact.id
    assert len(contact_service.get_all_contacts()) == 0


def test_delete_nonexistent_contact(contact_service):

    with pytest.raises(ContactNotFoundError):
        contact_service.delete_contact("invalid-id")


# PERSISTENCE TEST
def test_contact_persistence(contact_service, tmp_path):

    contact = contact_service.add_contact(
        "Hamza",
        "03001234567"
    )

    repository = CSVRepository()

    new_service = ContactService(
        repository,
        str(tmp_path / "contacts.csv")
    )

    loaded_contact = new_service.get_contact(contact.id)

    assert loaded_contact.name == "Hamza"
    assert loaded_contact.id == contact.id
