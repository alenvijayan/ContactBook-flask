from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------- DB CONNECTION ----------
def get_db():
    conn = sqlite3.connect('contacts.db')
    conn.row_factory = sqlite3.Row
    return conn

# ---------- HOME ----------
@app.route('/')
def home():
    return render_template('home.html')

# ---------- ADD CONTACT ----------
@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']

        conn = get_db()
        conn.execute("INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
                     (name, phone, email))
        conn.commit()
        conn.close()
        return redirect('/view')

    return render_template('add.html')

# ---------- VIEW CONTACTS ----------
@app.route('/view')
def view_contacts():
    conn = get_db()
    contacts = conn.execute("SELECT * FROM contacts").fetchall()
    conn.close()
    return render_template('view.html', contacts=contacts)

# ---------- SEARCH CONTACT ----------
@app.route('/search', methods=['GET', 'POST'])
def search_contact():
    result = None

    if request.method == 'POST':
        query = request.form['query']
        conn = get_db()
        result = conn.execute("SELECT * FROM contacts WHERE name LIKE ? OR phone LIKE ?",
                              ('%' + query + '%', '%' + query + '%')).fetchall()
        conn.close()

    return render_template('search.html', result=result)

# ---------- DELETE CONTACT ----------
@app.route('/delete/<int:id>')
def delete_contact(id):
    conn = get_db()
    conn.execute("DELETE FROM contacts WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/view')


if __name__ == '__main__':
    app.run(debug=True)
