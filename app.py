from flask import Flask, render_template, request
import db

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    conn = db.get_connection()
    if conn is None:
        return render_template('add_book.html', message="Database connection failed. Please check MySQL setup.")
    cursor = conn.cursor()
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        if title and author:
            try:
                cursor.execute("INSERT INTO books (title, author, available) VALUES (%s, %s, 1)", (title, author))
                conn.commit()
            except Exception as e:
                conn.rollback()
                print(f"Error in add_book: {e}")
    cursor.close()
    conn.close()
    return render_template('add_book.html')

@app.route('/view_books')
def view_books():
    conn = db.get_connection()
    if conn is None:
        return render_template('view_books.html', message="Database connection failed. Please check MySQL setup.", books=[])
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, author, available FROM books")
    books = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('view_books.html', books=books)

@app.route('/add_member', methods=['GET', 'POST'])
def add_member():
    conn = db.get_connection()
    if conn is None:
        return render_template('add_member.html', message="Database connection failed. Please check MySQL setup.")
    cursor = conn.cursor()
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        if name and email:
            try:
                cursor.execute("INSERT INTO members (name, email) VALUES (%s, %s)", (name, email))
                conn.commit()
            except Exception as e:
                conn.rollback()
                print(f"Error in add_member: {e}")
    cursor.close()
    conn.close()
    return render_template('add_member.html')

@app.route('/view_members')
def view_members():
    conn = db.get_connection()
    if conn is None:
        return render_template('view_members.html', message="Database connection failed. Please check MySQL setup.", members=[])
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email FROM members")
    members = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('view_members.html', members=members)

@app.route('/issue_book', methods=['GET', 'POST'])
def issue_book():
    conn = db.get_connection()
    if conn is None:
        return render_template('issue_book.html', message="Database connection failed. Please check MySQL setup.")
    cursor = conn.cursor()
    if request.method == 'POST':
        book_id = request.form.get('book_id')
        member_id = request.form.get('member_id')
        if book_id and member_id:
            try:
                cursor.execute("INSERT INTO transactions (book_id, member_id, type) VALUES (%s, %s, 'issue')", (book_id, member_id))
                cursor.execute("UPDATE books SET available = 0 WHERE id = %s", (book_id,))
                conn.commit()
            except Exception as e:
                conn.rollback()
                print(f"Error in issue_book: {e}")
    cursor.close()
    conn.close()
    return render_template('issue_book.html')

@app.route('/return_book', methods=['GET', 'POST'])
def return_book():
    conn = db.get_connection()
    if conn is None:
        return render_template('return_book.html', message="Database connection failed. Please check MySQL setup.")
    cursor = conn.cursor()
    if request.method == 'POST':
        book_id = request.form.get('book_id')
        member_id = request.form.get('member_id')
        if book_id and member_id:
            try:
                cursor.execute("INSERT INTO transactions (book_id, member_id, type) VALUES (%s, %s, 'return')", (book_id, member_id))
                cursor.execute("UPDATE books SET available = 1 WHERE id = %s", (book_id,))
                conn.commit()
            except Exception as e:
                conn.rollback()
                print(f"Error in return_book: {e}")
    cursor.close()
    conn.close()
    return render_template('return_book.html')

@app.route('/view_transactions')
def view_transactions():
    conn = db.get_connection()
    if conn is None:
        return render_template('view_transactions.html', message="Database connection failed. Check MySQL setup.", transactions=[])
    cursor = conn.cursor()
    cursor.execute("""
        SELECT t.id, b.title, m.name, t.type, t.created_at
        FROM transactions t
        JOIN books b ON t.book_id = b.id
        JOIN members m ON t.member_id = m.id
    """)
    transactions = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('view_transactions.html', transactions=transactions)


if __name__ == '__main__':
    app.run(debug=True)