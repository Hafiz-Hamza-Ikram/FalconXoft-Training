from models.contact import Contact

def test_contact_creation():
    contact = Contact(
        name="Hamza Ikram",
        phone="+923001278997",
        email="hamza@gmail.com",
        address="Jhelum"
    )

    assert contact.name == "Hamza Ikram"
    assert contact.phone == "+923001278997"
    assert contact.email == "hamza@gmail.com"
    assert contact.address == "Jhelum"

def test_contact_generates_unique_ids():
    contact1 = Contact(name="Ali", phone="03001234567")
    contact2 = Contact(name="Ahmed", phone="03111234567")

    assert contact1.id != contact2.id

def test_optional_fields():
    contact = Contact(name="Ali", phone="03001234567")

    assert contact.email == ""
    assert contact.address == ""