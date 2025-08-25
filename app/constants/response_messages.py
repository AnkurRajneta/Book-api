class ResponseMessages:
    class Books:
        GET_ALL_BOOKS = "Retrieved all books from the database"
        INSERT_BOOKS = "Inserting a book in database"
        GET_BOOK_BY_ID = "Retrieving book from id"
        UPDATED_BOOK = "Updated book based on particular id"
        DELETED_BOOK = "Deleted book based on paticular id"

    class Reviews:
        INSERT_REVIEWS = "Inserting a review of a book"
        UPDATED_REVIEWS= "Updated a book review"
        DELETED_REVIEWS= "Deleted a book review"

    
    class User:
        INSERT_USER = "Inserting a new user"
        GET_ALL_USER = "Retrieving all user from the database"
        GET_USER_BY_ID = "Retrieving user by id"
        UPDATE_USER_BY_ID = "Updating user by id"
        DELETED_USER = "Deleting User"

    class Auth:
        LOGGED_IN_USER_SUCCESSFULLY = "JWT Token is generated successfully"
        REGISTER_USER = "User Register successfully"