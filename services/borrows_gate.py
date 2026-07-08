from models.borrow import Borrow
from utils.file_handler import FileHandler
import config

class BorrowsGate:
    
    @staticmethod
    def borrow_book(username: str, title_book: str, borrowed_at: str, returned_at: str | None):
        new_borrow = Borrow(username=username, title_book=title_book, borrowed_at=borrowed_at, returned_at=returned_at)
        borrows = FileHandler.load_borrows(config.BORROWS_FILE)
        borrows.append(new_borrow)
        FileHandler.save(config.BORROWS_FILE, borrows)
        
    @staticmethod
    def return_book(username: str, title_book: str):
        borrows = FileHandler.load_borrows(config.BORROWS_FILE)
        data = []
        for item in borrows:
            if item.username != username and item.title_book != title_book:
                data.append(item)
        print("Terimakasih sudah mengembalikan buku")
        FileHandler.save(config.BORROWS_FILE, data)
        
        