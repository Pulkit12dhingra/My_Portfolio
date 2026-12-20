from django.test import TestCase


class PersonalPageTests(TestCase):
    def test_home_page_renders(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_contact_page_renders(self):
        response = self.client.get("/contact/")
        self.assertEqual(response.status_code, 200)
