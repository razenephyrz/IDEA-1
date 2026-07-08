from models.book import Book

class UserLibrary:
    def __init__(
        self,
        username: str,
        books: list[Book] | None = None,
    ):
        self._username = username
        self._books = books or []
    
    @property
    def username(self) -> str:
        return self._username
    
    @property
    def books(self) -> list[Book] | None:
        return self._books
    
    def to_dict(self) -> dict:
        return {
            "username" : self.username,
            "content" : [book.to_dict() for book in self.books]   
        }
        
    @classmethod
    def from_dict(cls, data: dict):
        books = [Book.from_dict(book) for book in data.get("content", [])]
        return cls(username=data["username"], books=books)            
        