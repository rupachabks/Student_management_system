import unittest

from app import app


class TestIntegration(unittest.TestCase):

    def setUp(self):

        app.config['WTF_CSRF_ENABLED'] = False

        self.app = app.test_client()

        self.app.testing = True


    def test_student_login_page_loads(self):

        response = self.app.get('/login')

        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):

     response = self.app.get('/login')

     self.assertEqual(
        response.status_code,
        200
    )

    def test_staff_login_page_loads(self):

     response = self.app.get('/staff_login')

     self.assertEqual(
        response.status_code,
        200
    )

    def test_admin_login_page_loads(self):

     response = self.app.get('/admin_login')

     self.assertEqual(
        response.status_code,
        200
    )
if __name__ == '__main__':

    unittest.main()