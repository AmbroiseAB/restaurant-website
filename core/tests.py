from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Category, MenuItem, Workspace, Booking
import datetime

class RestaurantModelTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Drinks", slug="drinks")
        self.item = MenuItem.objects.create(
            category=self.category,
            name="Coffee",
            description="Freshly brewed",
            price=2.50
        )
        self.workspace = Workspace.objects.create(
            name="Testing Cubicle",
            description="Quiet place",
            price_per_hour=10.00,
            features="Desk, WiFi"
        )

    def test_menu_item_creation(self):
        self.assertEqual(str(self.item), "Coffee")
        self.assertTrue(self.item.is_available)

    def test_booking_validation(self):
        # Past date should fail
        past_date = timezone.now().date() - datetime.timedelta(days=1)
        booking = Booking(
            name="Test User",
            email="test@example.com",
            workspace=self.workspace,
            date=past_date,
            guests=2
        )
        from django.core.exceptions import ValidationError
        with self.assertRaises(ValidationError):
            booking.full_clean()

class RestaurantViewTests(TestCase):
    def test_menu_view_status(self):
        url = reverse('core:menu')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_home_page_status(self):
        url = reverse('core:home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
