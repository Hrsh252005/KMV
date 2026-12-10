from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory, TestCase
from django.urls import resolve, reverse

User = get_user_model()

class NavigationSmokeTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.client_user = User.objects.create_user(
            username="testclient@example.com",
            email="testclient@example.com",
            password="StrongPassword123!",
        )

    def _get_with_resolver(self, route_name, view_func, user=None):
        url = reverse(route_name)
        request = self.factory.get(url)
        request.resolver_match = resolve(url)
        request.user = user or AnonymousUser()
        return view_func(request)