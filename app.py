from flask import Flask, request, redirect
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_
import os
from data_models import db, Author, Book


app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(basedir, 'data/library.sqlite')}"

db.init_app(app)


from flask import render_template, request
from datetime import datetime


@app.route("/")
def home():
    """
    Fetch all the books from databse.
    Display them on home.html.
    Display can be sorted by title, year and author
    respectively ascending and descending.
    Sort by Title ascending is default.
    Additionally books can be searched by title or author.
    
    """
    #default sort
    sort = request.args.get("sort", "title")
    direction = request.args.get("direction", "asc")
    
    search_title = request.args.get("search_title")
    search_author = request.args.get("search_author")

    books_query = Book.query

    if search_title:
        books_query = books_query.filter(
            Book.title.ilike(f"%{search_title}%")
            )

    if search_author:
        books_query = books_query.join(Author).filter(
            Author.name.ilike(f"%{search_author}%")
            )

    books = books_query.all()

    #then sorting
    if sort == "title":
        column = Book.title

    elif sort == "year":
        column = Book.publication_year

    elif sort == "author":
        #only works if db.relationship("Author".. in class Book
        books_query = books_query.join(Author)
        column = Author.name
    else:
        column = Book.title

    if direction == "desc":
        books = books_query.order_by(column.desc()).all()
    else:
        books = books_query.order_by(column.asc()).all()

    return render_template(
        "home.html",
        books=books,
        sort=sort,
        direction=direction,
        search_title=search_title,
        search_author=search_author
    )


@app.route("/add_author", methods=["GET", "POST"])
def add_author():
    """
    Reads the fields in the form.
    Adds an Author to the database if all prerequisites are met.
    """
    success = False
    #get field values
    if request.method == "POST":
        name = request.form["name"]
        birth_date = request.form["birthdate"]
        date_of_death = request.form["date_of_death"]

        #check for missing fields
        if not name or not birth_date:
            return render_template("add_author.html", success=False, error="Missing fields")

        #safely convert to date
        try:
            birth_date = datetime.strptime(birth_date, "%Y-%m-%d").date()

            if date_of_death:
                date_of_death = datetime.strptime(date_of_death, "%Y-%m-%d").date()
            else:
                date_of_death = None

        except ValueError:
            return render_template("add_author.html", success=False, error="Invalid date format")

        #create new Author object
        new_author = Author(
            name=name,
            birth_date=birth_date,
            date_of_death=date_of_death
        )

        #add new Author to database
        db.session.add(new_author)
        db.session.commit()

        success = True

    #render .html
    return render_template(
        "add_author.html",
        success=success
    )


@app.route("/add_book", methods=["GET", "POST"])
def add_book():
    """
    Reads the fields in the form.
    Adds a Book to the database if all prerequisites are met.
    """
    success = False
    #get authors for dropdown
    authors = Author.query.all()

    #get field values
    if request.method == "POST":
        title = request.form["title"]
        isbn = request.form["isbn"]
        publication_year = request.form["publication_year"]
        author_id = request.form["author_id"]

        #check for missing fields
        if not title or not isbn or not publication_year or not author_id:
            return render_template(
                    "add_book.html", 
                    success=False, 
                    error="Missing fields", 
                    authors=authors
                    )

        #safely convert to int
        try:
            publication_year = int(publication_year)
            author_id = int(author_id)
        except ValueError:
            return render_template(
                    "add_book.html", #
                    success=False, 
                    error="Invalid number format", 
                    authors=authors
                    )

        #create new Book object
        new_book = Book(
            title=title,
            isbn=isbn,
            publication_year=publication_year,
            author_id=author_id
        )
        #add new Book to database
        db.session.add(new_book)
        db.session.commit()

        success = True
    #render .html
    return render_template(
        "add_book.html",
        success=success,
        authors=authors
    )


@app.route("/book/<int:book_id>/delete", methods=["POST"])
def delete_book(book_id):
    """
    Delete book by id.
    Redirect back to home.
    Author is automaticly deleted if he has no books to his name.
    """

    book = Book.query.get_or_404(book_id)
    
    author = book.author

    db.session.delete(book)
    db.session.commit()
    
    #author cleanup 
    if len(author.books) == 0:
        db.session.delete(author)
        db.session.commit()

    return redirect("/")


with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True, port=5002)