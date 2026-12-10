from database import sessionLocal
from model.books import Book
from schema import BooksCreate,BooksUpdate,BooksResponse
from fastapi import status
class BookRepository:
    def __init__(self):
        self.connection = sessionLocal()


    def add_book(self, book: Book):
        self.connection.add(book)
        self.connection.commit()
        self.connection.refresh(book)
        return book
    
    def update_book(self, isbn: str, data: dict):
        existBook = self.connection.query(Book).filter(Book.isbn == isbn).first()
        if existBook:
            for key, value in data.items():
                setattr(existBook, key,value)
            self.connection.commit()
            self.connection.flush()
            self.connection.refresh(existBook)
            # return existBook
            return {
                "message": "Books Update Successfully",
                "data": existBook,
                "status": status.HTTP_200_OK
                }
        else:
             return {
                    "message": "Books not found",
                    "data": existBook,
                    "status": status.HTTP_404_NOT_FOUND
                }
        
    def all_books(self):
        bookList = self.connection.query(Book).all()
        return bookList

    def book_with_isbn(self, isbn):
        print(isbn)
        existsBook = self.connection.query(Book).filter(Book.isbn == isbn).first()
        if existsBook:
            return existsBook
    def book_delete(self, isbn):
        existBook = self.connection.query(Book).filter(Book.isbn == isbn).first()
        if existBook is None:
            return {"message": "Book is not found","data":None, "status": 400}
        self.connection.delete(existBook)
        self.connection.commit()

        return  {"message": "Book is delete Successfully","data":existBook, "status": 200}


  
