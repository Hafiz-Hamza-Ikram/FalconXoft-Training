
from storage.csv_repository import CSVRepository
from services.contact_service import ContactService
from services.search_service import SearchService
from exceptions.errors import (
    ContactNotFoundError,
    DuplicateContactError,
    InvalidContactError
)


FILENAME = "data/contacts.csv"


def display_menu():

    print("\n========== CONTACT MANAGEMENT SYSTEM ==========")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contacts")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    print("================================================")


def add_contact(service):

    print("\n--- ADD CONTACT ---")

    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email (optional): ")
    address = input("Enter address (optional): ")

    try:
        contact = service.add_contact(name, phone, email, address)

        print("\nContact added successfully!")
        print(contact)

    except (InvalidContactError, DuplicateContactError) as error:
        print(f"\nError: {error}")


def view_contacts(service):

    print("\n--- ALL CONTACTS ---")

    contacts = service.get_all_contacts()

    if not contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(contacts, start=1):

        print(f"\nContact #{index}")
        print(f"Name: {contact.name}")
        print(f"Phone: {contact.phone}")
        print(f"Email: {contact.email}")
        print(f"Address: {contact.address}")


def select_contact(service):

    contacts = service.get_all_contacts()

    if not contacts:
        print("\nNo contacts found.")
        return None

    print("\n========== SELECT CONTACT ==========")

    for index, contact in enumerate(contacts, start=1):
        print(f"{index}. {contact.name} - {contact.phone}")

    print("0. Back")

    while True:

        try:
            choice = int(input("\nSelect contact: "))

            if choice == 0:
                return None

            if 1 <= choice <= len(contacts):
                return contacts[choice - 1]

            print("Invalid selection. Try again.")

        except ValueError:
            print("Please enter a valid number.")


def search_contacts(service):

    print("\n--- SEARCH CONTACTS ---")

    query = input("Enter search query: ")

    search_service = SearchService(service.get_all_contacts())

    results = search_service.search(query)

    if not results:
        print("No matching contacts found.")
        return

    print(f"\nFound {len(results)} matching contact(s):")

    for index, contact in enumerate(results, start=1):

        print(f"\nContact #{index}")
        print(f"Name: {contact.name}")
        print(f"Phone: {contact.phone}")
        print(f"Email: {contact.email}")
        print(f"Address: {contact.address}")


def update_contact(service):

    print("\n--- UPDATE CONTACT ---")

    contact = select_contact(service)

    if contact is None:
        return

    print(f"\nUpdating contact: {contact.name}")
    print("Leave a field empty to keep its current value.")

    name = input(f"New name [{contact.name}]: ")
    phone = input(f"New phone [{contact.phone}]: ")
    email = input(f"New email [{contact.email}]: ")
    address = input(f"New address [{contact.address}]: ")

    try:
        service.update_contact(
            contact.id,
            name=name if name else None,
            phone=phone if phone else None,
            email=email if email else None,
            address=address if address else None
        )

        print("\nContact updated successfully!")

    except ContactNotFoundError as error:
        print(f"\nError: {error}")

    except (InvalidContactError, DuplicateContactError) as error:
        print(f"\nError: {error}")


def delete_contact(service):

    print("\n--- DELETE CONTACT ---")

    contact = select_contact(service)

    if contact is None:
        return

    print(f"\nSelected contact: {contact.name}")
    print(f"Phone: {contact.phone}")

    confirmation = input(
        "\nAre you sure you want to delete this contact? (y/n): "
    )

    if confirmation.lower() != "y":
        print("Deletion cancelled.")
        return

    try:
        deleted_contact = service.delete_contact(contact.id)

        print(f"\nDeleted contact: {deleted_contact.name}")

    except ContactNotFoundError as error:
        print(f"\nError: {error}")


def main():

    repository = CSVRepository()

    service = ContactService(
        repository,
        FILENAME
    )

    while True:

        display_menu()

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_contact(service)

        elif choice == "2":
            view_contacts(service)

        elif choice == "3":
            search_contacts(service)

        elif choice == "4":
            update_contact(service)

        elif choice == "5":
            delete_contact(service)

        elif choice == "6":
            print("\nThank you for using Contact Management System!")
            break

        else:
            print("\nInvalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()
