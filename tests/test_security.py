import unittest

from app import app


class TestSecurity(unittest.TestCase):

    def setUp(self):

        self.app = app.test_client()

        self.app.testing = True


    def test_admin_dashboard_requires_login(self):

        response = self.app.get(
            '/admin_dashboard',
            follow_redirects=False
        )

        self.assertEqual(
            response.status_code,
            302
        )

    def test_staff_dashboard_requires_login(self):

        response = self.app.get(
         '/staff_dashboard',
          follow_redirects=False
        )

        self.assertEqual(
          response.status_code,
          302
        )


    def test_student_dashboard_requires_login(self):

        response = self.app.get(
            '/student_dashboard',
            follow_redirects=False
        )

        self.assertEqual(
            response.status_code,
            302
        )

    def test_logout_route_exists(self):

        response = self.app.get('/logout')

        self.assertEqual(
          response.status_code,
          302
        )    


    def test_view_requests_requires_login(self):
        response = self.app.get(
            '/view_requests',
            follow_redirects=False
        )

        self.assertEqual(
            response.status_code,
            302
        )


    def test_submit_request_requires_login(self):
        response = self.app.get(
            '/submit_request',
            follow_redirects=False
        )

        self.assertEqual(
            response.status_code,
            302
        )
if __name__ == '__main__':

    unittest.main()