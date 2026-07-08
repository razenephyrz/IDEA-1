from book import Book

new_book = Book("Metamorphosis", "Franz Kafka", 2019, 233)

def test_add_some_book():
    assert new_book.title == "Metamorphosis"