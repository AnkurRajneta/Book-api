from enum import Enum
class TableName:
    BOOK = "books"
    REVIEW = "reviews"
    USER = "user"

class UserRoleEnum(str, Enum):
    ADMIN = "Admin"
    USER = "User"

class Different(str, Enum):
    ADD = "add"
    UPDATE = "update"
    DELETE = "delete"
    GET = "get"
    REVIEW = "review"
    USERS = "all"
    
