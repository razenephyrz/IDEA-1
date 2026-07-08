from utils.file_handler import FileHandler

class Borrow:
    def __init__(
        self, 
        username : str,
        title_book : str,
        borrowed_at : str,
        returned_at : str | None = None
    ):
        self._username = username
        self._title_book = title_book
        self._borrowed_at = borrowed_at
        self._returned_at = returned_at
    
    @property
    def username(self) -> str:
        return self._username
    
    @property
    def title_book(self) -> str:
        return self._title_book
    
    @property
    def borrowed_at(self) -> str:
        return self._borrowed_at
    
    @property
    def returned_at(self) -> str | None:
        return self._returned_at is not None
    
    @username.setter
    def username(self, new_value: str):
        self._username = new_value
        
    @title_book.setter
    def title_book(self, new_value: str):
        self._title_book = new_value
    
    def to_dict(self) -> dict:
        return {
            "username" : self.username,
            "title_book" : self.title_book,
            "borrowed_at" : self.borrowed_at,
            "returned_at" : self.returned_at,
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            username=data["username"],
            title_book=data["title_book"],
            borrowed_at=data["borrowed_at"],
            returned_at=data["returned_at"],
        )
    
    
        
    