from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import DiaryEntry


class DiaryEntryCrudTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="writer",
            password="test-password",
        )
        self.client.force_login(self.user)

    def test_home_dashboard_and_entry_pages_render(self):
        response = self.client.get(reverse("diary:home"))
        self.assertContains(response, "A little space")

        self.assertEqual(self.client.get(reverse("diary:dashboard")).status_code, 200)
        self.assertEqual(self.client.get(reverse("diary:entry_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("diary:entry_create")).status_code, 200)

    def test_user_can_create_view_update_and_delete_entry(self):
        create_url = reverse("diary:entry_create")
        response = self.client.post(
            create_url,
            {
                "title": "First entry",
                "content": "Today was a good day.",
                "mood": "Happy",
            },
            follow=True,
        )

        entry = DiaryEntry.objects.get()
        self.assertEqual(entry.user, self.user)
        self.assertEqual(
            response.redirect_chain,
            [
                (
                    reverse("diary:entry_detail", kwargs={"pk": entry.pk}),
                    302,
                )
            ],
        )
        self.assertContains(response, "Your diary entry was saved.")
        self.assertContains(response, "First entry")
        self.assertContains(
            self.client.get(reverse("diary:entry_list")),
            "First entry",
        )
        detail_url = reverse("diary:entry_detail", kwargs={"pk": entry.pk})
        self.assertContains(self.client.get(detail_url), "Today was a good day.")
        self.assertEqual(
            self.client.get(
                reverse("diary:entry_update", kwargs={"pk": entry.pk})
            ).status_code,
            200,
        )

        response = self.client.post(
            reverse("diary:entry_update", kwargs={"pk": entry.pk}),
            {
                "title": "Updated entry",
                "content": "I updated this entry.",
                "mood": "Calm",
            },
            follow=True,
        )
        entry.refresh_from_db()
        self.assertEqual(entry.title, "Updated entry")
        self.assertEqual(entry.mood, "Calm")
        self.assertEqual(
            response.redirect_chain,
            [
                (
                    reverse("diary:entry_detail", kwargs={"pk": entry.pk}),
                    302,
                )
            ],
        )
        self.assertContains(response, "Your diary entry was updated.")

        delete_url = reverse("diary:entry_delete", kwargs={"pk": entry.pk})
        self.assertEqual(self.client.get(delete_url).status_code, 200)
        self.assertTrue(DiaryEntry.objects.filter(pk=entry.pk).exists())
        response = self.client.post(delete_url, follow=True)
        self.assertEqual(
            response.redirect_chain,
            [(reverse("diary:entry_list"), 302)],
        )
        self.assertContains(response, "&quot;Updated entry&quot; was deleted.")
        self.assertFalse(DiaryEntry.objects.filter(pk=entry.pk).exists())

    def test_user_cannot_view_another_users_entry(self):
        another_user = get_user_model().objects.create_user(username="another")
        entry = DiaryEntry.objects.create(
            user=another_user,
            title="Private entry",
            content="Private",
            mood="Thoughtful",
        )

        response = self.client.get(
            reverse("diary:entry_detail", kwargs={"pk": entry.pk})
        )

        self.assertEqual(response.status_code, 404)

    def test_empty_submission_shows_form_errors(self):
        response = self.client.post(reverse("diary:entry_create"), {})

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].is_bound)
        self.assertIn("title", response.context["form"].errors)
