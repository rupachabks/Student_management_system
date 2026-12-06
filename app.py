"""
Student Support Case Management System

This web application allows students to:
- Register an account
- Log into the system
- Submit support requests
- Track support request status

Staff members can:
- Log into the staff portal
- View support requests
- Update request status
- Add staff notes

Developed using Flask and SQLite as part of
COM7033 Secure Software Development.
"""
# Import CSRFProtect to protect the application against Cross-Site Request Forgery (CSRF) attacks.
from flask_wtf.csrf import CSRFProtect

# Security functions used for password hashing
# and password verification.
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

# Flask components used for routing, handling requests,
# rendering HTML templates and managing user sessions.
from flask import Flask, render_template, request, redirect, session

# Used to record support request submission and update dates.
from datetime import datetime

# SQLite database module used for persistent data storage.
import sqlite3

# Create the Flask application instance.
app = Flask(__name__)

# Enable CSRF protection for the Flask application.
csrf = CSRFProtect(app)

# Secret key used to secure user session data.
# In a production environment this should be
# stored securely using environment variables.
app.secret_key = "mysecretkey"

# Audit Log Function
def log_action(username, action):

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO audit_log
    (username, action, action_date)
    VALUES (?, ?, ?)
    """,
    (
        username,
        action,
        datetime.now().strftime("%d/%m/%Y %H:%M")
    ))

    conn.commit()

    conn.close()

# Homepage providing navigation to student registration,
# student login and staff login services.
@app.route('/')
def home():
    return render_template('home.html')

# Handles student account registration and stores
# user information in the system database.
@app.route('/register', methods=['GET', 'POST'])
def register():

    # Process registration details submitted
    # through the student registration form.
    if request.method == 'POST':

        # Retrieve student information entered
        # through the registration form.
        student_id = request.form['student_id']
        course = request.form['course']
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        # Input Validation

        if not student_id.strip():

            return "Student ID is required"

        if not name.strip():

            return "Name is required"

        if not course.strip():

            return "Course is required"

        if not email.strip():

            return "Email is required"

        if not password.strip():

            return "Password is required"

        if '@' not in email or '.' not in email:

            return "Please enter a valid email address"

        if len(password) < 8:

            return "Password must be at least 8 characters long"

        if not student_id.isdigit():

            return "Student ID must contain numbers only"

        # Check if email already exists
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT * FROM users WHERE email = ?""", (email,))
        existing_user = cursor.fetchone()
        if existing_user:
            conn.close()
            return "Email already exists"
        
        # Convert plaintext password into a secure hash
        # before storing it in the database.
        password_hash = generate_password_hash(password)

        # Connect to the SQLite database to
        # store the new student account.
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        # Insert student account details into
        # the users table.
        cursor.execute("""
        INSERT INTO users
        (student_id, name, course, email, password)
        VALUES (?, ?, ?, ?, ?)
        """, (student_id, name, course, email, password_hash))

        # Save changes permanently to the database.
        conn.commit()

        # Close database connection after
        # completing the registration process.
        conn.close()

        # Display confirmation message after
        # successful account creation.
        return "Registration Successful"

    return render_template('register.html')

# Student dashboard providing access to
# support request services and student features.
@app.route('/student_dashboard')
def student_dashboard():

    # Prevent unauthenticated users from
    # accessing protected dashboard resources.
    if session.get('role') != 'student':
        return redirect('/login')

    # Display the student dashboard after
    # successful authentication.
    return render_template('student_dashboard.html')

# Authenticates registered students and creates
# a session for accessing protected resources.
@app.route('/login', methods=['GET', 'POST'])
def login():

    # Process credentials submitted through
    # the student login form.
    if request.method == 'POST':

        # Retrieve login credentials entered
        # by the student.
        email = request.form['email']
        password = request.form['password']

        # Connect to the database to verify
        # the student's account information.
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        # Verify submitted credentials against
        # records stored in the users table.
        cursor.execute("""
        SELECT * FROM users
        WHERE email = ?
        """, (email,))

        # Retrieve matching user record if
        # authentication is successful.
        user = cursor.fetchone()         
        # Close database connection after
        # authentication has been completed.
        conn.close()

        # Create a session for authenticated users
        # and redirect them to the dashboard.
        if  user and check_password_hash(user[5], password):
                   
            # Store user identifier in the session
            # to maintain authenticated access.
            session['student_id']= user[1]
            session['role'] = 'student'
            session['student_name'] = user[2]
            log_action(user[1], "Student logged in")

            return redirect('/student_dashboard')

        # Display an error message if the supplied
        # credentials do not match any account.
        else:
            return "Invalid Email or Password"
        
    # Display the login page for users who
    # have not yet authenticated.
    return render_template('login.html')

# Allows authenticated students to submit
# new support requests for university services.
@app.route('/submit_request', methods=['GET', 'POST'])
def submit_request():
    if 'student_id' not in session:
        return redirect('/login')
    selected_category = request.args.get('category')

    # Process support request information
    # submitted by the student.
    if request.method == 'POST':

        # Retrieve support request details
        # provided through the submission form.
        student_id = request.form['student_id']
        category = request.form['category']
        description = request.form['description']
        if not category.strip():

          return "Please select a category"

        if not description.strip():

         return "Description is required"

        if len(description) < 10:

          return "Description must be at least 10 characters long"

        # Record the request submission date
        # for auditing and case tracking purposes.
        submission_date = datetime.now().strftime("%d/%m/%Y")

        # Connect to the database to store
        # the new support request.
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        # Insert support request information and
        # assign the default status of Pending.
        cursor.execute("""
        INSERT INTO support_requests
        (student_id, category, description, submission_date, status)
        VALUES (?, ?, ?, ?, ?)
        """, (student_id,
              category,
              description,
              submission_date,
              'Pending'))

        # Save support request details to
        # permanent database storage.
        conn.commit()

        # Close the database connection after
        # successful request creation.
        conn.close()

        # Display confirmation that the support
        # request has been submitted successfully.
        return render_template(
    'success.html',
    message="Request Submitted Successfully"
)
    # Display the support request submission form.
    return render_template('submit_request.html', selected_category=selected_category)

# Displays support requests submitted by the
# currently authenticated student.
@app.route('/view_requests')
def view_requests():

    # Prevent unauthenticated users from viewing
    # support case information.
    if 'student_id' not in session:
        return redirect('/login')

    # Retrieve the authenticated student's
    # identifier from the active session.
    student_id = session['student_id']

    # Connect to the database to retrieve
    # the student's support requests.
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Retrieve only requests associated with
    # the currently logged-in student.
    cursor.execute("""
    SELECT * FROM support_requests
    WHERE student_id = ?
    """, (student_id,))

    # Store retrieved support request records
    # for display within the dashboard.
    requests = cursor.fetchall()

    # Close database connection after
    # completing data retrieval.
    conn.close()

    # Display all support requests linked
    # to the authenticated student account.
    return render_template(
        'view_requests.html',
        requests=requests
    )

# Staff dashboard used to monitor and manage
# student support requests across the system.
@app.route('/staff_dashboard')
def staff_dashboard():

    # Restrict access to authorised staff members
    # and prevent unauthorised dashboard access.
    if session.get('role') != 'staff':
        return redirect('/staff_login')

    # Connect to the database to retrieve
    # support case information.
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()


    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Retrieve all support requests to enable
    # staff case review and management.
    cursor.execute("""
    SELECT * FROM support_requests
    """)

    # Store support request records for display
    # within the staff management dashboard.
    requests = cursor.fetchall()

    # Close database connection after
    # data retrieval has completed.
    conn.close()

    # Display support requests for staff review
    # and case management activities.
    return render_template(
        'staff_dashboard.html',
        requests=requests
    )

# Allows support staff to update the status
# of student support requests and record
# internal case management notes.
@app.route('/update_status/<int:request_id>', methods=['GET', 'POST'])
def update_status(request_id):

    # Process support case updates submitted
    # by authorised staff members.
    if request.method == 'POST':

        # Retrieve updated case status and
        # staff notes from the management form.
        status = request.form['status']
        staff_notes = request.form['staff_notes']
        assigned_staff = session['staff']

        # Record the most recent modification
        # date to support auditing and tracking.
        last_updated_date = datetime.now().strftime("%d/%m/%Y")

        # Connect to the database to update
        # support case information.
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        # Update support request information and
        # store the latest case management details.
        cursor.execute("""
        UPDATE support_requests
        SET status = ?, staff_notes = ?, assigned_support = ?, last_updated_date = ?
        WHERE request_id = ?
        """, (status, staff_notes, assigned_staff, last_updated_date, request_id))

        # Save updated case information
        # to permanent storage.
        conn.commit()
        log_action(session['staff'], f"Updated support request: {request_id}")

        # Close database connection following
        # completion of the update process.
        conn.close()

        # Confirm successful update of
        # support request information.
        return "Status Updated Successfully"

    # Display case update form for
    # support staff members.
    return render_template('update_status.html')

# Authenticates support staff and provides
# access to administrative case management functions.
@app.route('/staff_login', methods=['GET', 'POST'])
def staff_login():

    # Process staff login credentials
    # submitted through the login form.
    if request.method == 'POST':

        # Retrieve staff authentication details
        # entered through the login form.
        username = request.form['username']
        password = request.form['password']

        # Connect to the database to verify
        # staff account credentials.
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        # Verify staff credentials against
        # records stored in the staff table.
        cursor.execute("""
        SELECT * FROM staff
        WHERE username = ?
        """, (username,))

        staff = cursor.fetchone()

        # Close database connection after
        # authentication verification.
        conn.close()

        # Create a staff session and grant
        # access to the management dashboard.
        if staff and check_password_hash(staff[2], password):
            # Store staff identifier within
            # the current authenticated session.
            session['staff']= username
            session['staff_name'] = username
            session['role'] = 'staff'
            log_action(username, "Staff member logged in")
            return redirect('/staff_dashboard')
        
        # Display an authentication error when
        # provided credentials are invalid.
        else:
            return "Invalid Staff Login"

    # Display staff login page for
    # unauthenticated users.
    return render_template('staff_login.html')

# Administrator Login Route
# Authenticates administrators using hashed passwords
# and creates an admin session to access admin-only features.
@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM admin
        WHERE username = ?
        """, (username,))

        admin = cursor.fetchone()

        conn.close()

        if admin and check_password_hash(admin[2], password):

            session['admin'] = username
            session['role'] = 'admin'
            log_action(username, "Administrator logged in")

            return redirect('/admin_dashboard')

        else:

            return "Invalid Admin Login"

    return render_template('admin_login.html')

# Admin dashboard route: checks admin login and displays the dashboard.
@app.route('/admin_dashboard')
def admin_dashboard():

    if session.get('role') != 'admin':

        return redirect('/admin_login')

    return render_template('admin_dashboard.html')

# Create Staff Account Route
@app.route('/create_staff', methods=['GET', 'POST'])
def create_staff():

    if 'admin' not in session:

        return redirect('/admin_login')

    if request.method == 'POST':

        username = request.form['username'].strip().lower()

        password = request.form['password']
        if not username.strip():

          return "Username is required"

        if not password.strip():

         return "Password is required"

        if len(password) < 8:

         return "Password must be at least 8 characters long"

        # Check if username already exists

        conn = sqlite3.connect('database.db')

        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM staff
            WHERE LOWER(username) = ?
            """, (username,))

        existing_staff = cursor.fetchone()
        
        if existing_staff:

            conn.close()

            return "Username already exists"

        conn.close()
            
        hashed_password = generate_password_hash(
            password
        )

        conn = sqlite3.connect('database.db')

        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO staff
        (username, password)
        VALUES (?, ?)
        """, (
            username,
            hashed_password
        ))

        conn.commit()
        log_action(session['admin'], f"Created staff account: {username}")

        conn.close()

        return "Staff Account Created Successfully"

    return render_template(
        'create_staff.html'
    )


# Terminates the current user session and
# removes all stored authentication data.
@app.route('/logout')
def logout():

    # Clear all session information to
    # securely log the user out.
    session.clear()

    # Redirect user to the homepage after logout.
    return redirect('/')

# Displays the audit log for administrators to review
@app.route('/audit_log')
def audit_log():

    if 'admin' not in session:

        return redirect('/admin_login')

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM audit_log
    ORDER BY log_id DESC
    """)

    logs = cursor.fetchall()

    conn.close()

    return render_template(
        'audit_log.html',
        logs=logs
    )

# View Staff Accounts Route
@app.route('/view_staff')
def view_staff():

    if 'admin' not in session:

        return redirect('/admin_login')

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM staff
    """)

    staff_members = cursor.fetchall()

    conn.close()

    return render_template(
        'view_staff.html',
        staff_members=staff_members
    )

# Delete Staff Route
@app.route('/delete_staff/<int:staff_id>')
def delete_staff(staff_id):

    if 'admin' not in session:

        return redirect('/admin_login')

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM staff
    WHERE staff_id = ?
    """, (staff_id,))

    conn.commit()

    conn.close()

    log_action(
        session['admin'],
        f"Deleted Staff Account ID {staff_id}"
    )

    return redirect('/view_staff')

# Edit Staff Route
@app.route('/edit_staff/<int:staff_id>',
           methods=['GET','POST'])
def edit_staff(staff_id):

    if 'admin' not in session:

        return redirect('/admin_login')

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    if request.method == 'POST':

        username = request.form['username']

        cursor.execute("""
        UPDATE staff
        SET username = ?
        WHERE staff_id = ?
        """,
        (
            username,
            staff_id
        ))

        conn.commit()

        log_action(
            session['admin'],
            f"Edited Staff Account ID {staff_id}"
        )

        conn.close()

        return redirect('/view_staff')

    cursor.execute("""
    SELECT *
    FROM staff
    WHERE staff_id = ?
    """, (staff_id,))

    staff = cursor.fetchone()

    conn.close()

    return render_template(
        'edit_staff.html',
        staff=staff
    )

# Start the Flask development server.
# Debug mode is enabled for development and
# should be disabled in a production environment.
if __name__ == '__main__':
    app.run(debug=True)
