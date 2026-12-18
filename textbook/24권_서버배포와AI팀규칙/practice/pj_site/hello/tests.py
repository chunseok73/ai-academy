from django.test import SimpleTestCase


class PageTests(SimpleTestCase):
    """팀 규칙: 고친 뒤에는 py manage.py test 가 OK여야 커밋합니다."""

    def test_index(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "우리 팀 사이트")

    def test_css_link(self):
        r = self.client.get("/")
        self.assertContains(r, "/static/css/site.css")
