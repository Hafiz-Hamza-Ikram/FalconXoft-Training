
from models.contact import Contact
from storage.csv_repository import CSVRepository

def test_save_and_load_contact(tmp_path):
    repository = CSVRepository()
    file_path = tmp_path / "contacts.csv"

    contact = Contact(
        name="Hamza Ikram",
        phone="+923001234567",
        email="hamza@gmail.com",
        address="Jhelum"
    )

    repository.save_contacts([contact], str(file_path))

    loaded_contacts = repository.load_contacts(str(file_path))

    assert len(loaded_contacts) == 1
    assert loaded_contacts[0].name == "Hamza Ikram"
    assert loaded_contacts[0].phone == "+923001234567"
    assert loaded_contacts[0].email == "hamza@gmail.com"
    assert loaded_contacts[0].address == "Jhelum"

def test_contact_id_persistence(tmp_path):
    repository = CSVRepository()
    file_path = tmp_path / "contacts.csv"

    contact = Contact("Ali", "03001234567")

    repository.save_contacts([contact], str(file_path))

    loaded_contacts = repository.load_contacts(str(file_path))

    assert loaded_contacts[0].id == contact.id

def test_missing_csv_file(tmp_path):
    repository = CSVRepository()
    file_path = tmp_path / "missing.csv"

    contacts = repository.load_contacts(str(file_path))

    assert contacts == []

def test_save_empty_contact_list(tmp_path):
    repository = CSVRepository()
    file_path = tmp_path / "contacts.csv"

    repository.save_contacts([], str(file_path))

    contacts = repository.load_contacts(str(file_path))

    assert contacts == []