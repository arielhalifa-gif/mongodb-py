"""
PyMongo CRUD Operations Exercise
=================================

This exercise will help you practice basic and intermediate MongoDB operations using PyMongo.

Setup Instructions:
1. Install pymongo: pip install pymongo --break-system-packages
2. Make sure MongoDB is running locally on port 27017
   Or update the connection string below to match your MongoDB instance

Database Schema:
- Database: library_db
- Collection: books
- Document structure:
  {
    "title": str,
    "author": str,
    "year": int,
    "genre": str,
    "pages": int,
    "available": bool,
    "rating": float (optional)
  }
"""

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from typing import List, Dict, Optional


# MongoDB Client Setup
def get_database():
    """
    Initialize and return MongoDB database connection.
    Uses local MongoDB instance by default.
    """
    try:
        # Connection string - modify if your MongoDB is hosted elsewhere
        client = MongoClient(
            "mongodb://localhost:27017/", serverSelectionTimeoutMS=5000
        )

        # Test the connection
        client.admin.command("ping")
        print("✓ Successfully connected to MongoDB!")

        # Return the database
        db = client["library_db"]
        return db

    except ConnectionFailure as e:
        print(f"✗ Failed to connect to MongoDB: {e}")
        print("Make sure MongoDB is running on localhost:27017")
        return None


# Get database and collection
db = get_database()
books_collection = db["books"] if db is not None else None


# =============================================================================
# EXERCISE FUNCTIONS - IMPLEMENT THESE!
# =============================================================================


def insert_book(
    title: str, author: str, year: int, genre: str, pages: int, available: bool = True
) -> str:
    """
    Function 1: INSERT a single book into the collection

    Args:
        title: Book title
        author: Author name
        year: Publication year
        genre: Book genre
        pages: Number of pages
        available: Availability status (default: True)

    Returns:
        str: The inserted document's _id as a string

    TODO: Implement this function to:
    - Create a document with the provided fields
    - Insert it into books_collection
    - Return the inserted_id as a string
    """
    if books_collection is None:
        return ""
    pass


def insert_multiple_books(books: List[Dict]) -> List[str]:
    """
    Function 2: INSERT multiple books at once

    Args:
        books: List of book dictionaries

    Returns:
        List[str]: List of inserted document IDs as strings

    TODO: Implement this function to:
    - Insert all books from the list into the collection
    - Return the list of inserted IDs as strings
    """
    if books_collection is None:
        return []
    pass


def find_all_books() -> List[Dict]:
    """
    Function 3: READ all books from the collection

    Returns:
        List[Dict]: List of all book documents

    TODO: Implement this function to:
    - Retrieve all documents from books_collection
    - Return them as a list of dictionaries
    """
    if books_collection is None:
        return []
    pass


def find_books_by_author(author: str) -> List[Dict]:
    """
    Function 4: READ books by a specific author

    Args:
        author: Author name to search for

    Returns:
        List[Dict]: List of books by the specified author

    TODO: Implement this function to:
    - Query books_collection for books by the given author
    - Return matching documents as a list
    """
    if books_collection is None:
        return []
    pass


def find_books_by_genre_and_year(genre: str, min_year: int) -> List[Dict]:
    """
    Function 5: READ books by genre published after a certain year

    Args:
        genre: Genre to filter by
        min_year: Minimum publication year (inclusive)

    Returns:
        List[Dict]: List of matching books

    TODO: Implement this function to:
    - Query for books of specified genre published in min_year or later
    - Use comparison operators ($gte)
    - Return matching documents
    """
    if books_collection is None:
        return []
    pass


def update_book_availability(title: str, available: bool) -> int:
    """
    Function 6: UPDATE a book's availability status

    Args:
        title: Title of the book to update
        available: New availability status

    Returns:
        int: Number of documents modified

    TODO: Implement this function to:
    - Find book by title
    - Update its 'available' field
    - Return the count of modified documents
    """
    if books_collection is None:
        return 0
    pass


def add_rating_to_book(title: str, rating: float) -> int:
    """
    Function 7: UPDATE - Add a rating field to a book

    Args:
        title: Title of the book
        rating: Rating value (0.0 to 5.0)

    Returns:
        int: Number of documents modified

    TODO: Implement this function to:
    - Find book by title
    - Add or update a 'rating' field with the given value
    - Return the count of modified documents
    """
    if books_collection is None:
        return 0
    pass


def increment_pages(title: str, additional_pages: int) -> int:
    """
    Function 8: UPDATE - Increment the page count of a book

    Args:
        title: Title of the book
        additional_pages: Number of pages to add

    Returns:
        int: Number of documents modified

    TODO: Implement this function to:
    - Use the $inc operator to increment the 'pages' field
    - Return the count of modified documents

    Hint: Use update_one with $inc operator
    """
    if books_collection is None:
        return 0
    pass


def delete_book_by_title(title: str) -> int:
    """
    Function 9: DELETE a book by its title

    Args:
        title: Title of the book to delete

    Returns:
        int: Number of documents deleted

    TODO: Implement this function to:
    - Delete the book with the specified title
    - Return the count of deleted documents
    """
    if books_collection is None:
        return 0
    pass


def delete_books_by_genre(genre: str) -> int:
    """
    Function 10: DELETE all books of a specific genre

    Args:
        genre: Genre of books to delete

    Returns:
        int: Number of documents deleted

    TODO: Implement this function to:
    - Delete all books matching the specified genre
    - Return the count of deleted documents
    """
    if books_collection is None:
        return 0
    pass


# =============================================================================
# TEST FUNCTIONS - Use these to test your implementations
# =============================================================================


def test_crud_operations():
    """
    Test function to verify all CRUD operations work correctly.
    Run this after implementing all functions above.
    """
    if books_collection is None:
        print("Cannot run tests - database connection failed")
        return

    print("\n" + "=" * 60)
    print("TESTING PYMONGO CRUD OPERATIONS")
    print("=" * 60)

    # Clear collection before testing
    books_collection.delete_many({})
    print("\n✓ Cleared collection for testing")

    # Test 1: Insert single book
    print("\n--- Test 1: Insert Single Book ---")
    book_id = insert_book("1984", "George Orwell", 1949, "Dystopian", 328)
    print(f"Inserted book with ID: {book_id}")

    # Test 2: Insert multiple books
    print("\n--- Test 2: Insert Multiple Books ---")
    sample_books = [
        {
            "title": "To Kill a Mockingbird",
            "author": "Harper Lee",
            "year": 1960,
            "genre": "Fiction",
            "pages": 324,
            "available": True,
        },
        {
            "title": "The Great Gatsby",
            "author": "F. Scott Fitzgerald",
            "year": 1925,
            "genre": "Fiction",
            "pages": 180,
            "available": True,
        },
        {
            "title": "Dune",
            "author": "Frank Herbert",
            "year": 1965,
            "genre": "Science Fiction",
            "pages": 688,
            "available": False,
        },
        {
            "title": "Foundation",
            "author": "Isaac Asimov",
            "year": 1951,
            "genre": "Science Fiction",
            "pages": 255,
            "available": True,
        },
    ]
    ids = insert_multiple_books(sample_books)
    print(f"Inserted {len(ids)} books")

    # Test 3: Find all books
    print("\n--- Test 3: Find All Books ---")
    all_books = find_all_books()
    print(f"Found {len(all_books)} books:")
    for book in all_books:
        print(f"  - {book['title']} by {book['author']}")

    # Test 4: Find books by author
    print("\n--- Test 4: Find Books by Author ---")
    orwell_books = find_books_by_author("George Orwell")
    print(f"Found {len(orwell_books)} book(s) by George Orwell")

    # Test 5: Find books by genre and year
    print("\n--- Test 5: Find Science Fiction Books After 1960 ---")
    scifi_books = find_books_by_genre_and_year("Science Fiction", 1960)
    print(f"Found {len(scifi_books)} Science Fiction books published after 1960:")
    for book in scifi_books:
        print(f"  - {book['title']} ({book['year']})")

    # Test 6: Update availability
    print("\n--- Test 6: Update Book Availability ---")
    modified = update_book_availability("Dune", True)
    print(f"Modified {modified} document(s)")

    # Test 7: Add rating
    print("\n--- Test 7: Add Rating to Book ---")
    modified = add_rating_to_book("1984", 4.8)
    print(f"Modified {modified} document(s)")

    # Test 8: Increment pages
    print("\n--- Test 8: Increment Page Count ---")
    modified = increment_pages("1984", 10)
    print(f"Modified {modified} document(s)")

    # Verify the update
    book = books_collection.find_one({"title": "1984"})
    if book:
        print(
            f"  1984 now has {book['pages']} pages and rating: {book.get('rating', 'N/A')}"
        )

    # Test 9: Delete single book
    print("\n--- Test 9: Delete Book by Title ---")
    deleted = delete_book_by_title("The Great Gatsby")
    print(f"Deleted {deleted} document(s)")

    # Test 10: Delete by genre
    print("\n--- Test 10: Delete Books by Genre ---")
    deleted = delete_books_by_genre("Science Fiction")
    print(f"Deleted {deleted} Science Fiction book(s)")

    # Final count
    print("\n--- Final Count ---")
    remaining = find_all_books()
    print(f"Remaining books: {len(remaining)}")
    for book in remaining:
        print(f"  - {book['title']}")

    print("\n" + "=" * 60)
    print("TESTING COMPLETE!")
    print("=" * 60)


if __name__ == "__main__":
    if books_collection is not None:
        print("\n📚 PyMongo CRUD Exercise")
        print("=" * 60)
        print("Implement the 10 functions above, then run this file to test!")
        print("=" * 60)

        # Uncomment the line below after implementing all functions
        # test_crud_operations()

        print("\n💡 Tip: Uncomment test_crud_operations() in main to run tests")
    else:
        print("\n❌ Cannot proceed without database connection")
        print("Please ensure MongoDB is running and try again")
