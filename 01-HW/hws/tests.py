from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Hw


class HwModelTests(TestCase):
    def test_str_returns_title(self):
        hw = Hw.objects.create(
            title="Test task",
            description="Description",
            due_date=timezone.now(),
            is_completed=False,
        )
        self.assertEqual(str(hw), "Test task")


class HwViewsTests(TestCase):
    def setUp(self):
        self.hw = Hw.objects.create(
            title="Initial task",
            description="Initial description",
            due_date=timezone.now(),
            is_completed=False,
        )

    def test_hw_list_view_status_code_and_template(self):
        url = reverse("hw_list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home.html")
        self.assertContains(response, "Initial task")

    def test_hw_create_view_creates_new_hw(self):
        url = reverse("hw_create")
        data = {
            "title": "New task",
            "description": "New description",
            "due_date": timezone.now(),
            "is_completed": False,
        }
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, 302)  # redirection
        self.assertTrue(Hw.objects.filter(title="New task").exists())

    def test_hw_update_view_updates_hw(self):
        url = reverse("hw_update", args=[self.hw.id])
        data = {
            "title": "Updated task",
            "description": "Updated description",
            "due_date": timezone.now(),
            "is_completed": False,
        }
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, 302)
        self.hw.refresh_from_db()
        self.assertEqual(self.hw.title, "Updated task")

    def test_hw_toggle_view_toggles_is_completed(self):
        self.assertFalse(self.hw.is_completed)

        url = reverse("hw_toggle", args=[self.hw.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 302)
        self.hw.refresh_from_db()
        self.assertTrue(self.hw.is_completed)

    def test_hw_delete_view_deletes_hw(self):
        url = reverse("hw_delete", args=[self.hw.id])

        # delete views typically expect a POST to confirm deletion
        response = self.client.post(url)

        self.assertEqual(response.status_code, 302)
        self.assertFalse(Hw.objects.filter(id=self.hw.id).exists())
