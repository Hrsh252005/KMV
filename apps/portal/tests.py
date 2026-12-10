from django.test import TestCase
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory, TestCase
from django.urls import resolve, reverse
from apps.portal import views

User = get_user_model()


class PortalAuthSmokeTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.user = User.objects.create_user(
            username='client@example.com',
            email='client@example.com',
            password='StrongPassword123!',
        )

    def _get_view(self, route_name, view_func, user=None):
        url = reverse(route_name)
        request = self.factory.get(url)
        request.resolver_match = resolve(url)
        request.user = user or AnonymousUser()
        return view_func(request)

    def test_login_and_register_pages_render(self):
        login_res = self._get_view('portal:login', views.client_login)
        register_res = self._get_view('portal:register', views.client_register)
        self.assertEqual(login_res.status_code, 200)
        self.assertEqual(register_res.status_code, 200)

    def test_authenticated_dashboard_renders(self):
        dash_res = self._get_view('portal:dashboard', views.dashboard, user=self.user)
        self.assertEqual(dash_res.status_code, 200)
