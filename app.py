
from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "mysecretkey"

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        student_id = request.form['student_id']
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO users
        (student_id, name, email, password)
        VALUES (?, ?, ?, ?)
        """, (student_id, name, email, password))

        conn.commit()
        conn.close()

        return "Registration Successful"

    return render_template('register.html')

@app.route('/student_dashboard')
def student_dashboard():

    if 'student_id' not in session:
        return redirect('/login')

    return render_template('student_dashboard.html')

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM users
        WHERE email = ? AND password = ?
        """, (email, password))

        user = cursor.fetchone()

        conn.close()

        if user:

            session['student_id']= user[1]

            return redirect('/student_dashboard')

        else:
            return "Invalid Email or Password"

    return render_template('login.html')

@app.route('/submit_request', methods=['GET', 'POST'])
def submit_request():

    if request.method == 'POST':

        student_id = request.form['student_id']
        category = request.form['category']
        description = request.form['description']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO support_requests
        (student_id, category, description, status)
        VALUES (?, ?, ?, ?)
        """, (student_id,
              category,
              description,
              'Pending'))

        conn.commit()
        conn.close()

        return "Request Submitted Successfully"

    return render_template('submit_request.html')

@app.route('/view_requests')
def view_requests():

    if 'student_id' not in session:
        return redirect('/login')

    student_id = session['student_id']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM support_requests
    WHERE student_id = ?
    """, (student_id,))

    requests = cursor.fetchall()

    conn.close()

    return render_template(
        'view_requests.html',
        requests=requests
    )

@app.route('/staff_dashboard')
def staff_dashboard():

    if 'staff' not in session:
        return redirect('/staff_login')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    ...

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM support_requests
    """)

    requests = cursor.fetchall()

    conn.close()

    return render_template(
        'staff_dashboard.html',
        requests=requests
    )

@app.route('/update_status/<int:request_id>', methods=['GET', 'POST'])
def update_status(request_id):

    if request.method == 'POST':

        status = request.form['status']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE support_requests
        SET status = ?
        WHERE request_id = ?
        """, (status, request_id))

        conn.commit()
        conn.close()

        return "Status Updated Successfully"

    return render_template('update_status.html')

@app.route('/staff_login', methods=['GET', 'POST'])
def staff_login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM staff
        WHERE username = ? AND password = ?
        """, (username, password))

        staff = cursor.fetchone()

        conn.close()

        if staff:
            session['staff']= username
            return redirect('/staff_dashboard')

        else:
            return "Invalid Staff Login"

    return render_template('staff_login.html')

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
