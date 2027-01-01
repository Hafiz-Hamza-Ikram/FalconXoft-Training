
from models.contact import Contact
from utils.validators import validate_name, validate_phone, validate_email
from utils.normalizer import normalize_phone
from exceptions.errors import (
    ContactNotFoundError,
    DuplicateContactError,
    InvalidContactError
)

class ContactService:

    def __init__(self, repository, filename):

        self.repository = repository
        self.filename = filename

        self.contacts = self.repository.load_contacts(filename)

    # CREATE
    def add_contact(self, name, phone, email="", address=""):

        if not validate_name(name):
            raise InvalidContactError("Invalid contact name.")

        if not validate_phone(phone):
            raise InvalidContactError("Invalid phone number.")

        if not validate_email(email):
            raise InvalidContactError("Invalid email address.")

        phone = normalize_phone(phone)

        for contact in self.contacts:
            if contact.phone == phone:
                raise DuplicateContactError("Contact already exists.")

        contact = Contact(
            name=name,
            phone=phone,
            email=email,
            address=address
        )

        self.contacts.append(contact)

        self.repository.save_contacts(self.contacts, self.filename)

        return contact

    # READ ONE
    def get_contact(self, contact_id):

        for contact in self.contacts:
            if contact.id == contact_id:
                return contact

        raise ContactNotFoundError("Contact not found.")

    # READ ALL
    def get_all_contacts(self):

        return self.contacts

    # UPDATE
    def update_contact(
        self,
        contact_id,
        name=None,
        phone=None,
        email=None,
        address=None
    ):

        contact = self.get_contact(contact_id)

        if name is not None:

            if not validate_name(name):
                raise InvalidContactError("Invalid contact name.")

            contact.name = name

        if phone is not None:

            if not validate_phone(phone):
                raise InvalidContactError("Invalid phone number.")

            normalized_phone = normalize_phone(phone)

            for existing_contact in self.contacts:
                if (
                    existing_contact.phone == normalized_phone
                    and existing_contact.id != contact_id
                ):
                    raise DuplicateContactError("Phone number already exists.")

            contact.phone = normalized_phone

        if email is not None:

            if not validate_email(email):
                raise InvalidContactError("Invalid email address.")

            contact.email = email

        if address is not None:
            contact.address = address

        self.repository.save_contacts(self.contacts, self.filename)

        return contact

    # DELETE
    def delete_contact(self, contact_id):

        contact = self.get_contact(contact_id)
        self.contacts.remove(contact)
        self.repository.save_contacts(self.contacts, self.filename)

        return contact