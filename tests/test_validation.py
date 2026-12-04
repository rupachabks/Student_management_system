import unittest

from app import app


class TestValidation(unittest.TestCase):

    def setUp(self):
        app.config['WTF_CSRF_ENABLED'] = False

        self.app = app.test_client()

        self.app.testing = True


    def test_invalid_email_registration(self):

        response = self.app.post(
            '/register',
            data={
                'student_id': '1001',
                'name': 'Bikas',
                'course': 'Data Science',
                'email': 'invalidemail',
                'password': 'password123'
            }
        )

        self.assertIn(
            b'Please enter a valid email address',
            response.data
        )


    def test_short_password_registration(self):

        response = self.app.post(
            '/register',
            data={
                'student_id': '1002',
                'name': 'Bikas',
                'course': 'Data Science',
                'email': 'bikas@test.com',
                'password': '123'
            }
        )

        self.assertIn(
            b'Password must be at least 8 characters long',
            response.data
        )


    def test_invalid_student_id_registration(self):

        response = self.app.post(
            '/register',
            data={
                'student_id': 'abc123',
                'name': 'Bikas',
                'course': 'Data Science',
                'email': 'bikas@test.com',
                'password': 'password123'
            }
        )

        self.assertIn(

         b'Student ID must contain numbers only',

         response.data

        )


    def test_duplicate_email(self):

     response = self.app.post(
        '/register',
        data={
            'student_id': '1001',
            'name': 'Bikas',
            'course': 'Data Science',
            'email': 'existing@test.com',
            'password': 'password123'
        }
    )

     self.assertEqual(
        response.status_code,
        200
    )
if __name__ == '__main__':

    unittest.main()