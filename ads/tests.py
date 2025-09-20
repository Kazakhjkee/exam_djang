"""Basic smoke tests for ads app."""
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Advertisement

User = get_user_model()

class AdViewsTests(TestCase):
    """Ensure views require auth and basic flows work."""
    def setUp(self) -> None:
        self.user = User.objects.create_user(username='u', password='p')

    def test_redirect_if_not_logged_in(self) -> None:
        resp = self.client.get(reverse('ads:list'))
        self.assertEqual(resp.status_code, 302)

    def test_login_and_open_list(self) -> None:
        self.client.login(username='u', password='p')
        resp = self.client.get(reverse('ads:list'))
        self.assertEqual(resp.status_code, 200)
