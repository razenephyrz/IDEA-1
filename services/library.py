from models.book import Book
from utils.file_handler import FileHandler
from services.auth import Authentication

import config

class Library:
    
    @staticmethod
    def get_books() -> list[Book]:
        return FileHandler.load_book(config.BOOKS_FILE)
    
    @staticmethod
    def add_book() -> list[Book]:
        books = []
        
        while True:
            title = input("Masukkan judul buku: ")
            author = input("Masukkan nama penulisnya: ")
            year = int(input("Masukkan tahun pembuatannya (0 jika tidak tahu): "))
            pages = int(input("Masukkan jumlah halaman (0 jika tidak tahu): "))
            new_book = Book(title, author, year, pages)
            books.append(new_book)
            print("Buku telah berhasil tersimpan")
            check = input("Apakah anda ingin menambah buku lagi? (y/n)")
            if check == "y":
                continue
            else:
                break
            
        return books
                
    @staticmethod
    def get_library(name: str):
        data = Library.get_books()
        for item in data:
            if item.name == name:
                return item.content
        return []
    
    @staticmethod
    def add_library():
        data = Library.get_books()
        user = Authentication.login()
        library = Library.get_library(user.username)
        new_books = Library.add_book()
        for book in new_books:
            library.append(book)
        
        for item in data:
            if item.username == user.username:
                item.content = library
                FileHandler.save("books.json", data)
                return True
        
        data.append({
            "username" : user.username,
            "content" : library
        })
        FileHandler.save("books.json", data)
        return True