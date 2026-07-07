class VariableReassigmentError(Exception):
    pass

class Book:
    def __init__(
            self, title: str,
            author: str,
            year: int | None = None,
            pages: int | None = None
        ):
        # if year is not None and year < 0:
        #     raise ValueError("Tahun tidak boleh negatif, kamu bukan Paleojavanicus dawg")
        # elif year == 0:
        #     return None
        # if pages is not None and pages <= 0:
        #     raise ValueError("Buku pasti punya 1 halaman, you're not Dragon Warrior bro")
        self._title = self._validate_value(title)
        self._author = self._validate_value(author)
        self._year = self._validate_number(year)
        self._pages = self._validate_number(pages)
    
    
    @property 
    def title(self) -> str:
        return self._title
    
    @property
    def author(self) -> str:
        return self._author
    
    @property
    def year(self) -> int:
        return self._year
    
    @property
    def pages(self) -> int:
        return self._pages
    
    @title.setter
    def title(self, new_title) -> str:
        self._title = self._validate_value(new_title)

    @author.setter
    def author(self, new_author) -> str:
        self._author = self._validate_value(new_author)
            
    @year.setter
    def year(self, value) -> int:
        if value is not None and self._year == value:
            return
        elif value is not None and value <= 0:
            raise ValueError("Tahun tidak boleh negatif, kamu bukan orang Babilonia")
        else:
            self._year = value
            
    @pages.setter
    def pages(self, value) -> int:
        if value is not None and self._pages == value:
            return
        elif value is not None and value <= 0:
            raise ValueError("Tahun tidak boleh negatif, kamu bukan orang Babilonia")
        else:
            self._pages = value
        
        
    def to_dict(self) -> dict:
        return {
            "title" : self.title,
            "author" : self.author,
            "year" : self.year,
            "pages" : self.pages,
        }
        

    @staticmethod
    def _validate_value(value: str) -> str:
        if not isinstance(value, str):
            raise TypeError("Input harus berupa string")
        
        value = value.strip()
        
        if not value:
            raise ValueError("Input tidak boleh kosong")
        return value
        
    @staticmethod
    def _validate_number(value: int):
        if not isinstance(value, int):
            raise TypeError("Masukkan angka yang valid")
        
        if value is not None and value < 0:
            raise ValueError("Masukkan angka positif, kamu bukan T-Rex dawg")
        elif value == 0:
            return None
        else:
            return value
    
    @classmethod    
    def from_dict(cls, data):
        required = {"title", "author"}
        for key in required:
            if key not in data:
                raise ValueError(f"'{key}' tidak ada")
        return cls(
            title=data["title"],
            author=data["author"],
            year=data.get("year"),
            pages=data.get("pages")
        )        
    
    def __repr__(self):
        return (
            f"Book("
            f"title={self.title!r}, "
            f"author={self.author!r}, "
            f"year={self.year}, "
            f"pages={self.pages}"
        )