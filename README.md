# Student Support Case Management System

## About The Project

This project was developed as part of the COM7033 Secure Software Development module.

The Student Support Case Management System provides a secure platform that allows students to access university support services online. Students are able to register accounts, log in securely, submit support requests and monitor the progress of their cases.

The system also provides dedicated portals for staff members and administrators. Staff users can review support requests, update case statuses and maintain support records, while administrators can manage staff accounts and review audit logs to monitor system activity.

The application was developed using Flask, SQLite, HTML and CSS while applying secure software development principles.



## Main Features

### Student Portal

Students can:

- Register a new account
- Log in securely
- Submit support requests
- Select support categories
- View submitted requests
- Track support request status
- Log out securely

### Staff Portal

Staff members can:

- Log in securely
- View support requests
- Review case information
- Update support request status
- Add staff notes
- Manage case progression
- Record actions in audit logs

### Administrator Portal

Administrators can:

- Log in securely
- Create staff accounts
- View staff accounts
- Edit staff accounts
- Delete staff accounts
- View audit logs
- Monitor system activity



## Support Categories

The system supports the following student services:

- Academic Support
- Wellbeing Support
- Financial Support
- Disability Support
- Accommodation Support



## Security Features Implemented

Security was considered throughout the development process and the following controls were implemented.

### Password Hashing

Passwords are never stored in plain text.

User passwords are secured using:

- generate_password_hash()
- check_password_hash()

provided by Werkzeug.

### Role-Based Access Control (RBAC)

The application uses three different user roles:

- Student
- Staff
- Administrator

Each role has access only to features relevant to their responsibilities.

### Session Management

Flask sessions are used to maintain authenticated user access.

Users are required to log in before accessing protected resources and session data is cleared during logout.

### CSRF Protection

The application uses Flask-WTF and CSRF protection to help prevent Cross-Site Request Forgery attacks.

### Input Validation

Input validation is implemented throughout the application including:

- Student registration
- Login forms
- Support request submission
- Staff account creation

### Audit Logging

The system records security-related activities including:

- Student logins
- Staff logins
- Administrator logins
- Staff account creation
- Staff account modification
- Staff account deletion
- Support request updates



## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Flask-WTF
- Werkzeug



## Database Structure

The application uses SQLite and contains the following tables:

- users
- staff
- admin
- support_requests
- audit_log
- sqlite_sequence




## Installation and Setup

### Install Dependencies


pip install -r requirements.txt


### Run the Application


python app.py


### Open the Application


http://127.0.0.1:5000



## STRIDE Threat Mitigation

| Threat | Mitigation |
|----------|-----------|
| Spoofing | Authentication and password hashing |
| Tampering | Input validation and access controls |
| Repudiation | Audit logging |
| Information Disclosure | Session management and password hashing |
| Denial of Service | Considered as a residual risk and discussed during threat modelling |
| Elevation of Privilege | Role-based access control |



## Additional Functionality Considered

Future improvements that could be added include:

- Multi-factor authentication
- Email notifications
- Advanced reporting features
- Enhanced case assignment functionality
- Cloud database integration



## Developed By

Name: Bikas Rupacha

Student ID: 2612342

Project: Student Support Case Management System

Course Module: COM7033 Secure Software Development

Leeds Trinity University city campus