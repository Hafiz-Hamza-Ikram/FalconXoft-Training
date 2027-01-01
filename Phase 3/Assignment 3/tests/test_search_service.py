
from models.contact import Contact
from services.search_service import SearchService


def create_search_service():

    contacts = [
        Contact(
            "Hamza Ikram",
            "+923001234567",
            "hamza@gmail.com",
            "Jhelum"
        ),
        Contact(
            "Ali Ahmed",
            "+923001234568",
            "ali@gmail.com",
            "Lahore"
        ),
        Contact(
            "Ahmed Khan",
            "+923001234569",
            "ahmed@gmail.com",
            "Jhelum"
        )
    ]

    return SearchService(contacts)


def test_search_by_name():

    search_service = create_search_service()

    results = search_service.search("Hamza")

    assert len(results) == 1
    assert results[0].name == "Hamza Ikram"


def test_search_by_phone():

    search_service = create_search_service()

    results = search_service.search("+923001234567")

    assert len(results) == 1
    assert results[0].name == "Hamza Ikram"


def test_search_by_email():

    search_service = create_search_service()

    results = search_service.search("hamza@gmail.com")

    assert len(results) == 1
    assert results[0].name == "Hamza Ikram"


def test_search_by_address():

    search_service = create_search_service()

    results = search_service.search("Jhelum")

    assert len(results) == 2


def test_partial_word_search():

    search_service = create_search_service()

    results = search_service.search("Ham")

    assert len(results) == 1
    assert results[0].name == "Hamza Ikram"


def test_empty_search():

    search_service = create_search_service()

    results = search_service.search("")

    assert results == []


def test_no_matching_results():

    search_service = create_search_service()

    results = search_service.search("Karachi")

    assert results == []


def test_multiple_matching_contacts():

    search_service = create_search_service()

    results = search_service.search("Ahmed")

    assert len(results) == 2
