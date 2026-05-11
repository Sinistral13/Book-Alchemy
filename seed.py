from app import app
from data_models import db, Author, Book
from datetime import date

with app.app_context():

    db.drop_all()
    db.create_all()

    # -------------------
    # AUTHORS
    # -------------------
    a1 = Author(name="J.K. Rowling", birth_date=date(1965, 7, 31), date_of_death=None)
    a2 = Author(name="George Orwell", birth_date=date(1903, 6, 25), date_of_death=date(1950, 1, 21))
    a3 = Author(name="J.R.R. Tolkien", birth_date=date(1892, 1, 3), date_of_death=date(1973, 9, 2))
    a4 = Author(name="Agatha Christie", birth_date=date(1890, 9, 15), date_of_death=date(1976, 1, 12))
    a5 = Author(name="Stephen King", birth_date=date(1947, 9, 21), date_of_death=None)
    a6 = Author(name="Isaac Asimov", birth_date=date(1920, 1, 2), date_of_death=date(1992, 4, 6))
    a7 = Author(name="Jane Austen", birth_date=date(1775, 12, 16), date_of_death=date(1817, 7, 18))
    a8 = Author(name="F. Scott Fitzgerald", birth_date=date(1896, 9, 24), date_of_death=date(1940, 12, 21))
    a9 = Author(name="Harper Lee", birth_date=date(1926, 4, 28), date_of_death=date(2016, 2, 19))
    a10 = Author(name="Dan Brown", birth_date=date(1964, 6, 22), date_of_death=None)

    db.session.add_all([a1,a2,a3,a4,a5,a6,a7,a8,a9,a10])
    db.session.commit()

    # -------------------
    # BOOKS
    # -------------------
    books = [
        Book(title="Harry Potter and the Sorcerer's Stone", isbn="9780747532743", publication_year=1997, author_id=a1.id),
        Book(title="1984", isbn="9780451524935", publication_year=1949, author_id=a2.id),
        Book(title="Animal Farm", isbn="9780451526342", publication_year=1945, author_id=a2.id),
        Book(title="The Hobbit", isbn="9780261103344", publication_year=1937, author_id=a3.id),
        Book(title="Murder on the Orient Express", isbn="9780062693662", publication_year=1934, author_id=a4.id),
        Book(title="The Shining", isbn="9780307743657", publication_year=1977, author_id=a5.id),
        Book(title="Foundation", isbn="9780553293357", publication_year=1951, author_id=a6.id),
        Book(title="Pride and Prejudice", isbn="9781503290563", publication_year=1813, author_id=a7.id),
        Book(title="The Great Gatsby", isbn="9780743273565", publication_year=1925, author_id=a8.id),
        Book(title="To Kill a Mockingbird", isbn="9780061120084", publication_year=1960, author_id=a9.id),
        Book(title="The Da Vinci Code", isbn="9780307474278", publication_year=2003, author_id=a10.id),
    ]

    db.session.add_all(books)
    db.session.commit()

    print("Database seeded successfully!")