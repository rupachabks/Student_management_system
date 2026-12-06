# System Testing

System testing was carried out to check that the Student Support Case Management System worked properly as a complete application.

The testing looked at how the different parts of the system worked together, including student and staff accounts, administrator functions, the Flask application, user sessions and the SQLite database.

The main aim was to make sure that all the important features worked as expected. This included creating user accounts, logging in, submitting support requests, managing cases, handling staff and administrator tasks, and keeping a record of activities.

A number of test cases were then carried out to check these features and identify any problems. The results were recorded to show how well the system performed.


### Student Workflow Testing

Student functionality was tested to ensure students could successfully register , authenticate, submit support requests, view their requests and securely log out of the system.


| Test ID | Test Case | Expected Result | Actual Result | Status |
|----------|----------|----------|----------|----------|
| SYS01 | Student Registration | Student account created | Student account created | Pass |
| SYS02 | Student Login | Student dashboard displayed | Student dashboard displayed | Pass |
| SYS03 | Submit Request | Request stored | Request stored | Pass |
| SYS04 | View My Requests | Student requests displayed | Student requests displayed | Pass |
| SYS05 | Student Logout | Redirect to homepage | Redirect to homepage | Pass |



### Staff Workflow Testing

Staff functionality was tested to verify that authorised staff members could access the staff dashboard, review support requests, update case status, add internal notes, assign support responsibilities and securely log out.

| Test ID | Test Performed | What Was Tested | Result |
|----------|---------------|----------------|---------|
| ST01 | Logged in using a valid staff account | Checked whether a staff member could access the dashboard using correct credentials | Login completed successfully and the dashboard was displayed |
| ST02 | Attempted login using an incorrect password | Verified that invalid credentials were rejected | Login was refused and an error message was displayed |
| ST03 | Attempted to access the staff dashboard without logging in | Checked access control on protected pages | System redirected the user to the staff login page |
| ST04 | Viewed submitted student support requests | Checked whether support requests were displayed correctly | All stored requests were displayed in the dashboard table |
| ST05 | Updated the status of a support request | Verified that staff members could manage case progress | Status was updated successfully and saved in the database |
| ST06 | Added notes to a support request | Tested staff note functionality | Notes were saved and associated with the selected request |
| ST07 | Logged into the system as a staff member | Checked audit log functionality | Staff login activity appeared in the audit log |
| ST08 | Updated a support request | Checked whether request updates were recorded | Request update activity appeared in the audit log |
| ST09 | Logged out of the system | Verified session termination | User session ended successfully and access to protected pages was removed |
| ST10 | Attempted to access administrator functions using a staff account | Checked role-based access control | Access was denied and administrator functions remained protected |


### Administrator Workflow Testing

The following tests were carried out to verify that administrator functionality was operating correctly and that access to administrative features was restricted to authorised users.

| Test ID | Test Performed | What Was Tested | Result |
|----------|---------------|----------------|---------|
| AD01 | Logged in using valid administrator credentials | Checked whether administrators could access the admin dashboard | Administrator login completed successfully and dashboard was displayed |
| AD02 | Attempted login using an incorrect password | Verified that invalid administrator credentials were rejected | Login was refused and an error message was displayed |
| AD03 | Accessed the Create Staff Account page | Checked whether administrators could create staff accounts | Create Staff page loaded successfully |
| AD04 | Created a new staff account | Tested staff account creation functionality | New staff account was created and stored in the database |
| AD05 | Attempted to create a staff account using an existing username | Verified duplicate account protection | System prevented duplicate account creation |
| AD06 | Viewed registered staff accounts | Checked whether all staff accounts could be displayed | Staff account information displayed correctly |
| AD07 | Edited an existing staff account | Verified update functionality | Staff account details updated successfully |
| AD08 | Deleted a staff account | Tested account deletion process | Staff account removed successfully |
| AD09 | Viewed audit logs | Checked whether administrator activity logs could be accessed | Audit logs displayed correctly |
| AD10 | Attempted to access administrator functions without administrator authentication | Verified administrator access restrictions | Access was denied and the user was redirected to the login page |
