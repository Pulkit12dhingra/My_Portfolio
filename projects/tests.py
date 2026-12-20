from django.test import TestCase

from .models import Post


class ProjectsPageTests(TestCase):
    def setUp(self):
        self.post = Post.objects.create(title="Test entry", body="Test body")

    def test_list_page_renders(self):
        response = self.client.get("/projects/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test entry")

    def test_detail_page_renders(self):
        response = self.client.get("/projects/{}".format(self.post.pk))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test body")
