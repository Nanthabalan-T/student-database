from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# DATABASE CONNECTION
conn = sqlite3.connect('students.db')

print("Database connected successfully")

# STUDENTS TABLE
conn.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    marks INTEGER
)
''')

print("Table created successfully")

conn.close()


# HOME PAGE
@app.route('/')
def home():
    return render_template('index.html')


# CREATE - ADD STUDENT
@app.route('/add', methods=['POST'])
def add_student():

    name = request.form['name']
    department = request.form['department']
    marks = request.form['marks']

    conn = sqlite3.connect('students.db')

    conn.execute(
        "INSERT INTO students (name, department, marks) VALUES (?, ?, ?)",
        (name, department, marks)
    )

    conn.commit()

    conn.close()

    return "Student added successfully!"


# READ - VIEW STUDENTS
@app.route('/students')
def view_students():

    conn = sqlite3.connect('students.db')

    cursor = conn.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return render_template('students.html', students=students)


# UPDATE STUDENT
@app.route('/update', methods=['GET', 'POST'])
def update_student():

    if request.method == 'POST':

        student_id = request.form['id']
        new_marks = request.form['marks']

        conn = sqlite3.connect('students.db')

        conn.execute(
            "UPDATE students SET marks = ? WHERE id = ?",
            (new_marks, student_id)
        )

        conn.commit()

        conn.close()

        return "Student Updated Successfully"

    return render_template('update.html')


# DELETE STUDENT
@app.route('/delete/<int:id>')
def delete_student(id):

    conn = sqlite3.connect('students.db')

    conn.execute(
        "DELETE FROM students WHERE id = ?",
        (id,)
    )

    conn.commit()

    conn.close()

    return f"Student with ID {id} deleted successfully!"


# SEARCH STUDENT
@app.route('/search', methods=['GET', 'POST'])
def search_student():

    students = []

    if request.method == 'POST':

        student_name = request.form['name']

        conn = sqlite3.connect('students.db')

        cursor = conn.execute(
            "SELECT * FROM students WHERE name = ?",
            (student_name,)
        )

        students = cursor.fetchall()

        conn.close()

    return render_template('search.html', students=students)


# RESET DATABASE
@app.route('/reset')
def reset_database():

    conn = sqlite3.connect('students.db')

    conn.execute("DELETE FROM students")

    conn.execute("DELETE FROM sqlite_sequence WHERE name='students'")

    conn.commit()

    conn.close()

    return "Database Reset Successfully"


if __name__ == '__main__':
    app.run(debug=True)