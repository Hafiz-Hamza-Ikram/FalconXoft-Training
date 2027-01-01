# Object-Oriented Contact Engine

**FalconXoft Training - Phase 3 Assignment**  
**Language:** Python  
**Testing framework:** pytest  
**Storage:** CSV

## Project Overview

The Object-Oriented Contact Engine is a modular, command-line Contact Management Application developed as the Phase 3 assignment for FalconXoft training.

It allows users to create, view, search, update, and delete contact records. Contact information is validated before it is saved, Pakistani mobile numbers are normalized into a consistent international format, and duplicate phone numbers are prevented. The application uses a searchable word index for contact lookup and stores records in a CSV file so that contact data remains available between application runs.

The code is organized into separate modules for the contact model, business logic, search, storage, validation, normalization, and custom exceptions.

## Features

- **Create contacts:** Add a contact with a name and phone number, plus optional email and address.
- **Read contacts:** View all saved contacts or retrieve a contact by its ID.
- **Update contacts:** Modify an existing contact while leaving fields unchanged when no new value is supplied.
- **Delete contacts:** Select and delete a contact after confirmation.
- **Input validation:** Validate names, Pakistani mobile numbers, and optional email addresses.
- **Phone normalization:** Convert common Pakistani local-number and international-number input formats into a consistent `+92` format.
- **Duplicate prevention:** Prevent two contacts from being saved with the same normalized phone number.
- **Indexed search:** Build a word-to-contact index using name, phone, email, and address fields. Search is case-insensitive, supports partial-word matches, and requires every term in a multi-word query to match the same contact. Query terms may appear in any order and across different searchable fields.
- **CSV persistence:** Load contacts when the application starts and save changes to `data/contacts.csv`.
- **Custom exceptions:** Use specific exceptions for invalid contact data, duplicate contacts, and contacts that cannot be found.
- **Automated tests:** Use pytest to test the model, services, repository, normalizer, search, and validators.

## Project Structure

```text
Assignment 3/
├── main.py                       # Command-line menu and user interaction
├── data/
│   └── contacts.csv              # Persistent contact records
├── models/
│   ├── __init__.py
│   └── contact.py                # Contact data model and UUID identifier
├── services/
│   ├── __init__.py
│   ├── contact_service.py        # Contact CRUD operations and business rules
│   └── search_service.py         # Search index and contact lookup
├── storage/
│   ├── __init__.py
│   └── csv_repository.py         # CSV loading and saving
├── utils/
│   ├── __init__.py
│   ├── normalizer.py             # Phone-number normalization
│   └── validators.py             # Contact input validation
├── exceptions/
│   ├── __init__.py
│   └── errors.py                 # Custom application exceptions
├── tests/
│   ├── __init__.py
│   ├── test_contact.py
│   ├── test_contact_service.py
│   ├── test_csv_repository.py
│   ├── test_normalizer.py
│   ├── test_search_service.py
│   └── test_validators.py
├── .gitignore
└── README.md
```

## Requirements

- Python 3
- `pytest` to run the automated test suite

The application itself uses Python's standard library; pytest is required for testing.

## Setup

1. Download or clone the project.
2. Open a terminal in the project directory (the directory containing `main.py`).
3. Install pytest:

   ```bash
   python -m pip install pytest
   ```

## Run the Application

Run the following command from the project root:

```bash
python main.py
```

The menu provides these operations:

1. Add Contact
2. View All Contacts
3. Search Contacts
4. Update Contact
5. Delete Contact
6. Exit

> **Note:** Run the application from the project root so the relative path `data/contacts.csv` resolves correctly.

## Run the Tests

From the project root, execute:

```bash
python -m pytest -v
```

To run the tests without verbose output:

```bash
python -m pytest -q
```

The current test suite contains **55 tests** across the six test modules:

| Test file | Main area covered | Test count |
|---|---|---:|
| `test_contact.py` | Contact model and identifiers | 3 |
| `test_contact_service.py` | Contact CRUD operations and business rules | 15 |
| `test_csv_repository.py` | CSV loading and saving | 4 |
| `test_normalizer.py` | Phone-number normalization | 6 |
| `test_search_service.py` | Search index and search behavior | 15 |
| `test_validators.py` | Name, phone, and email validation | 12 |
| **Total** | | **55** |

## Application Design

The project separates responsibilities into layers:

- **Presentation layer — `main.py`:** Displays the menu, collects user input, calls services, and prints results.
- **Model layer — `models/contact.py`:** Represents a contact and assigns it a UUID-based identifier.
- **Service layer — `services/`:** Implements contact-management rules and search functionality.
- **Storage layer — `storage/csv_repository.py`:** Reads contact records from and writes them to CSV.
- **Utility layer — `utils/`:** Contains reusable validation and phone-normalization functions.
- **Exception layer — `exceptions/errors.py`:** Defines application-specific exception types.
- **Test layer — `tests/`:** Verifies the behavior of the application's components using pytest.

## Contact Data

Each contact record contains:

| Field | Description |
|---|---|
| `id` | Unique identifier generated with Python's `uuid4()` |
| `name` | Contact's name |
| `phone` | Normalized Pakistani mobile number |
| `email` | Optional email address |
| `address` | Optional address |

Records are stored in `data/contacts.csv`. Keep this file to retain the application's saved contacts between runs. The CSV file can be opened with spreadsheet software, but it should retain its header columns (`id`, `name`, `phone`, `email`, `address`).

## Search Behavior

The search service builds an inverted index from each contact's name, phone number, email, and address. Each indexed word maps to the contacts containing that word.

Search behavior includes:

- Case-insensitive matching.
- Partial-word matching.
- Multi-word queries where **all** query terms must match the same contact.
- Query terms can appear in any order and in different searchable fields.
- Results are returned in the original contact-list order.

For example, a query such as `Ali Ahmed` can match a contact whose name is `Ali Ahmed`, while a query such as `Ali Jhelum` can match when `Ali` is in the name and `Jhelum` is in the address.

## Learning Outcomes

This project demonstrates practical use of:

- Object-Oriented Programming and classes/objects.
- Modular code organization and separation of responsibilities.
- CRUD operations and basic business-rule enforcement.
- Input validation and data normalization.
- Python file handling and CSV persistence.
- Dictionaries and sets for indexed searching.
- Custom exception handling.
- Automated unit testing with pytest.

---

**Submitted for:** FalconXoft Training - Phase 3  
**Assignment title:** Object-Oriented Contact Engine
