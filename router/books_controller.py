from fastapi import APIRouter, status, HTTPException
from service.bookService import BooksService
from schema import BooksCreate, BooksResponse,BooksListResponse, BooksUpdate,BooksDeleteResponse,BooksUpdateResponse


router = APIRouter(prefix = "/Library", tags=["Library"])

@router.get("/book-list", response_model=BooksListResponse, status_code=status.HTTP_200_OK)
def get_all_book():
    service = BooksService()
    try:
        allBooks = service.all_books()
        return {
        "data": allBooks,
        "total": len(allBooks)
        }
    except:
        raise ValueError("Data not found")
    
@router.post("/book-create", response_model=BooksResponse,  status_code=status.HTTP_201_CREATED)
def add_book(book_create:BooksCreate):
    service = BooksService()
    try:
        newBook = service.add_books(book_create)
        return newBook
        
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Internal Servre Error"
        )



@router.delete("/book-delete/{isbn}", response_model=BooksDeleteResponse, status_code=status.HTTP_200_OK)
def delete_book(isbn):
    service = BooksService()
    try:
        removeBook = service.delete_book(isbn)
        print(removeBook)
        return {"message": removeBook.get('message'), "data": removeBook.get('data'), "status_code": removeBook.get('status')}
       
    except Exception as e:
        raise HTTPException(
            detail=str(e),
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT
        )

@router.patch("/book-update/{isbn}", response_model=BooksUpdateResponse)
def update_book(isbn, update_book:BooksUpdate):
    service = BooksService()
    try:
        updateBook = service.update_book(isbn, update_book)
        print(updateBook)
        return {
            "message": updateBook.get("message"),
            "data": updateBook.get("data"),
            "status_code":  updateBook.get("status") 
            }
    except Exception as e:
        raise HTTPException(
            detail=str(e),
            status_code=status.HTTP_404_NOT_FOUND
        )