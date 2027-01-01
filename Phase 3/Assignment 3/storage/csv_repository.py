
import csv
from models.contact import Contact

class CSVRepository:

    def save_contacts(self, contacts, filename):

        fieldnames = ["id", "name", "phone", "email", "address"]

        with open(filename, "w", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for contact in contacts:
                writer.writerow({
                    "id": contact.id,
                    "name": contact.name,
                    "phone": contact.phone,
                    "email": contact.email,
                    "address": contact.address
                })

    def load_contacts(self, filename):

        contacts = []

        try:
            with open(filename, "r", newline="", encoding="utf-8") as file:

                reader = csv.DictReader(file)

                for row in reader:

                    contact = Contact(
                        name=row["name"],
                        phone=row["phone"],
                        email=row["email"],
                        address=row["address"]
                    )

                    contact.id = row["id"]

                    contacts.append(contact)

        except FileNotFoundError:
            return []

        return contacts
