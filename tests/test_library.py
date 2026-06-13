from modules.books import add_book
from modules.members import add_member


def test_book():

    try:

        add_book(
            "Test Book",
            "Author",
            "Testing",
            1
        )

        print(
            "Book Test Passed"
        )

    except Exception as e:

        print(
            "Book Test Failed",
            e
        )


def test_member():

    try:

        add_member(
            "Test User",
            "test@gmail.com",
            "9999999999"
        )

        print(
            "Member Test Passed"
        )

    except Exception as e:

        print(
            "Member Test Failed",
            e
        )


test_book()
test_member()