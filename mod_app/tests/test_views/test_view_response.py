from django.test import Client, TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from unittest.mock import MagicMock, patch
from mod_app.models import Film, Analysis, TeachingResources, Tag, BibliographyItem
from mod_app.models.baselink_models import Video


class TestViewResponse(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.client = Client()
        cls.view_urls = [
            "home",
            "film_list",
            "analysis_list",
            "additional_resources_list",
            "tag_list",
            "bibliography",
            "mentions_api",
        ]
        cls.detail_view_urls = [
            "film_detail",
            "analysis_detail",
            "tr_detail",
            "er_detail",
            "ec_detail",
            "tag_detail",
        ]
        cls.bibilography = BibliographyItem.objects.create(
            short_citation="Test Short Citation", full_citation="Test Full Citation"
        )
        cls.film = Film.objects.create(title="Test Film", release_date="2020")
        cls.analysis = Analysis.objects.create(title="Test Analysis")
        cls.tr = TeachingResources.objects.create(title="Test TeachingResources")
        cls.tag = Tag.objects.create(name="Test Tag")

    def test_views_http_response(self):
        for view_url in self.view_urls:
            with self.subTest(view=view_url):
                response = self.client.get(reverse(view_url))
                self.assertEqual(response.status_code, 200)

    def test_base_template_includes_feedback_modal(self):
        response = self.client.get(reverse("home"))

        self.assertContains(response, 'aria-controls="feedback-modal"')
        self.assertContains(
            response,
            "mailto:museumofdreamworlducl@gmail.com?subject=Museum%20of%20Dreamworlds%20website%20feedback",
        )
        self.assertContains(response, "Open mail app")

    def test_detail_views_http_response(self):
        for detail_view_url in self.detail_view_urls:
            with self.subTest(view=detail_view_url):
                response = self.client.get(reverse(detail_view_url, args=[1]))
                self.assertEqual(response.status_code, 200)

    def test_film_filter_is_preserved_across_pages(self):
        films = [
            Film.objects.create(title=f"Paginated Film {index}", release_date=2020)
            for index in range(21)
        ]
        for index, film in enumerate(films):
            Video.objects.create(
                url=f"https://example.com/video-{index}",
                description=f"Video {index}",
                film=film,
            )

        page_one = self.client.get(reverse("film_list"), {"filter": "video", "page": 1})
        self.assertEqual(page_one.status_code, 200)
        self.assertEqual(page_one.context["page_obj"].paginator.count, 21)
        self.assertContains(page_one, "Show all films")
        self.assertNotContains(
            page_one, "Show films available for viewing on this site"
        )
        self.assertContains(page_one, "?page=2&amp;filter=video")
        self.assertContains(page_one, "?filter=video&amp;page=1")
        self.assertContains(page_one, "?filter=video")

        page_two = self.client.get(reverse("film_list"), {"filter": "video", "page": 2})
        self.assertEqual(page_two.status_code, 200)
        self.assertEqual(len(page_two.context["page_obj"].object_list), 1)
        self.assertContains(page_two, "?page=1&amp;filter=video")

    def test_unfiltered_film_list_shows_video_filter_button_only(self):
        response = self.client.get(reverse("film_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Show films available for viewing on this site")
        self.assertNotContains(response, "Show all films")

    @patch("mod_app.views.boto3.Session")
    def test_bucket_items_view_http_response(self, mock_boto_session):
        User.objects.create_user(username="testuser", password="testpass")
        self.client.login(username="testuser", password="testpass")
        mock_boto_session.return_value = MagicMock()

        response = self.client.get(reverse("view_bucket_items"))
        self.assertEqual(response.status_code, 200)

    def test_bucket_items_view_unauthenticated_user(self):
        response = self.client.get(reverse("view_bucket_items"))
        self.assertEqual(response.status_code, 302)
