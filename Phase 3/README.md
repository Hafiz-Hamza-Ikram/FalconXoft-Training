# Phase 3 - Python Object-Oriented & Structured Programming

**Training:** FalconXoft  
**Week:** 3  
**Main project:** Object-Oriented Contact Engine  
**Primary language:** Python  
**Testing framework:** `pytest`

## Overview

Phase 3 focuses on moving from procedural programming toward structured, modular, object-oriented Python development. The week combines core Python concepts with practical work on data structures, file handling, automated testing, package organization, version control, and problem-solving.

The weekend milestone is to build a modular Contact Management Application. The project brings together the week's topics: object modeling, CRUD operations, dictionaries and sets, input validation, phone-number normalization, search indexing, CSV persistence, and automated tests.

## Focus and Objectives

By the end of this phase, the goal is to be able to:

- Explain when to use Python lists, dictionaries, and sets, and understand their practical performance characteristics.
- Model real-world entities using classes and objects.
- Use constructors and common special methods, including `__init__`, `__repr__`, and `__eq__`.
- Apply encapsulation and choose appropriate responsibilities for classes and modules.
- Read and write structured files using `open()`, context managers, and CSV tools.
- Handle malformed or incomplete CSV rows safely.
- Write and run automated tests with `pytest`, including tests for edge cases and invalid input.
- Distinguish composition from inheritance and recognize when each relationship is appropriate.
- Organize code into reusable modules and packages.
- Understand finite state machine modeling and basic recursive logic.
- Use Git to track work and make clear, meaningful commits.

## Weekly Schedule

| Day | Focus | Topics and activities |
|---|---|---|
| **Monday** | Review and environment setup | Review Week 2; prepare for interviews; initialize a Git repository; practice clear commit standards. |
| **Tuesday** | Lecture 1 — Data structures and OOP | Compare lists, dictionaries, and sets; study data-structure performance profiles; practice encapsulation, `__init__`, `__repr__`, `__eq__`, and object domain modeling. |
| **Wednesday** | Files and testing | Work with `open()` and context managers; parse CSV files; consider malformed-row handling; learn `pytest` fundamentals. |
| **Thursday** | Software design and modularity | Compare composition and inheritance; split code into packages and modules; introduce finite state machine modeling; practice code reviews. |
| **Friday** | Quiz and problem solving | Complete the 45-minute quiz; practice recursive logic fundamentals. |
| **Weekend** | Exit project | Implement the Course 0 Exit Project: the Object-Oriented Contact Engine. |

## Weekend Milestone — Object-Oriented Contact Engine

### Project objective

Build a modular and fully tested Contact Management Application using Python Object-Oriented Programming. The application must provide complete CRUD functionality for contact records and retain data between runs.

### Core requirements

- **Create:** Add new contact records.
- **Read:** View saved contacts and search for a contact.
- **Update:** Modify existing contact information.
- **Delete:** Remove a contact record.
- **Phone normalization:** Convert supported phone-number formats into a consistent format before comparison and storage.
- **Duplicate prevention:** Use normalized phone numbers to identify and prevent duplicate contacts.
- **Search indexing:** Build a string-based index to support efficient contact lookup.
- **CSV persistence:** Load and save contact records in CSV format so data remains available between application runs.
- **Modular design:** Separate models, services, storage, utilities, and exceptions into reusable modules.
- **Automated testing:** Use `pytest` to test core functionality, edge cases, invalid inputs, and persistence behavior.

### Project location

The exit project is included in the `Assignment 3/` folder. Its own `README.md` documents the application in more detail, including its modules, setup, execution, data format, and search behavior.

### Project structure

```text
Phase 3/
├── README.md                  # Phase 3 learning plan and milestones
└── Assignment 3/
    ├── README.md              # Contact Engine project documentation
    ├── main.py                # Command-line application entry point
    ├── data/
    │   └── contacts.csv       # Persistent contact records
    ├── models/                # Contact model
    ├── services/              # CRUD and search logic
    ├── storage/               # CSV repository
    ├── utils/                 # Validation and normalization
    ├── exceptions/            # Custom exceptions
    └── tests/                 # pytest test modules
```

## Run the Exit Project

Use Python 3. Open a terminal in the `Assignment 3/` directory—the directory containing `main.py`—and install the testing dependency:

```bash
python -m pip install pytest
```

Start the application:

```bash
python main.py
```

Run the automated test suite:

```bash
python -m pytest -v
```

For compact test output:

```bash
python -m pytest -q
```

**Note:** Run the application from the `Assignment 3/` project root because the current application uses the relative data path `data/contacts.csv`.

**FalconXoft Training - Phase 3**  
*Python Object-Oriented & Structured Programming*
