from repository.bookRepository import BookRepository
from model.books import Book
from schema import BooksCreate, BooksUpdate, BooksResponse,BooksListResponse,BooksDeleteResponse
class BooksService():
    def __init__(self):
        self.connection = BookRepository()


    def add_books(self, books_create: BooksCreate):
        exitsBook = self.connection.book_with_isbn(books_create.isbn)
        if exitsBook:
            raise ValueError("Book with ISBN is already Exits")

        model = Book(**books_create.model_dump())
        newBook = self.connection.add_book(model)
        return newBook

        

    def all_books(self):
        allBookList = self.connection.all_books()
        return allBookList

    def delete_book(self, isbn):
        result =  self.connection.book_delete(isbn)
        return result
    
    def update_book(self, isbn, update_book:BooksUpdate):
        data = update_book.model_dump(exclude_unset=True, exclude_none=True)
        result =  self.connection.update_book(isbn, data)
        return result
