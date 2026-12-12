from pydantic import BaseModel, ConfigDict
from typing import Optional, List

class BooksCreate(BaseModel):
    name:str
    isbn: str
    category: str
    author: str
    quantity: int
    price: float

class BooksResponse(BooksCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

# List response
class BooksListResponse(BaseModel):
    data: List[BooksResponse]
    total: int


class BooksUpdate(BaseModel):
    name : Optional[str] = None
    category : Optional[str] = None
    author: Optional[str] = None
    quantity : Optional[int] = None
    price : Optional[float] = None

class BooksUpdateResponse(BaseModel):
    message: str
    data: BooksResponse | None = None
    status_code: int

# Delete response
class BooksDeleteResponse(BaseModel):
    message: str
    data: Optional[BooksResponse] = None,
    status_code: int
    

    


