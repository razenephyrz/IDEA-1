import json
from models.book import Book 
from models.user import User
from models.borrow import Borrow


class FileHandler:
                    
    @staticmethod
    def load_book(filename: str) -> list[Book]:
        books = []
        try:
            with open(filename, "r") as file:
                data = json.load(file)
                
                for item in data:
                    books.append(Book.from_dict(item))
        except FileNotFoundError:
            print("File tidak ditemukan")
        return books
        
    @staticmethod
    def load_user(filename: str) -> list[User]:
        users = []
        try: 
            with open(filename, "r") as file:
                data = json.load(file)
                for item in data:
                    users.append(User.from_dict(item)) 
        except (FileNotFoundError, json.JSONDecodeError):
            data = []
        return users
    
    @staticmethod
    def load_borrows(filename: str) -> list[Borrow]:
        borrows = []
        try:
            with open(filename, "r") as file:
                data = json.load(file)
                for item in data:
                    borrows.append(Borrow.from_dict(item))
        except (FileNotFoundError, json.JSONDecodeError):
            data = []
        return borrows
    
    @staticmethod
    def save(filename: str, objects: list):
        data = []
        for item in objects:
            value = item.to_dict()
            data.append(value)
        try:
            with open(filename, "w") as file:
                json.dump(data, file, indent=4)
        except FileNotFoundError:
            print("File tidak ditemukan")
        