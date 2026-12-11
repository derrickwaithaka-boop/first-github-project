from lib.book import Book


def test_book_initializes_with_attributes_and_zero_current_page():
    book = Book("Clean Code", "Robert C. Martin", 464)

    assert book.title == "Clean Code"
    assert book.author == "Robert C. Martin"
    assert book.total_pages == 464
    assert book.current_page == 0


def test_read_pages_updates_current_page_and_caps_at_total_pages():
    book = Book("Clean Code", "Robert C. Martin", 100)

    book.read_pages(30)
    assert book.current_page == 30

    book.read_pages(80)
    assert book.current_page == 100