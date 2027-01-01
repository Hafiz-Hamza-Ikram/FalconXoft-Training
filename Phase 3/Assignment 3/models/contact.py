from uuid import uuid4

class Contact:

    def __init__(self, name, phone, email="", address=""):

        self.id = str(uuid4())

        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}, Phone: {self.phone}"