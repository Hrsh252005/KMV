from django.test import RequestFactory, SimpleTestCase
from django.urls import resolve, reverse

from apps.broker.views import dashboard as broker_dashboard
from apps.portal.views import dashboard as portal_dashboard
from apps.public.views import home as public_home


class NavigationSmokeTests(SimpleTestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def _get_with_resolver(self, route_name, view_func):
        url = reverse(route_name)
        request = self.factory.get(url)
        request.resolver_match = resolve(url)
        return view_func(request)

    def test_public_home_renders_base_header_and_nav(self):
        response = self._get_with_resolver('public:home', public_home)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="/static/css/output.css"')
        self.assertContains(response, 'aria-label="Main navigation"')
        self.assertContains(response, reverse('portal:dashboard'))
        self.assertContains(response, reverse('broker:dashboard'))

    def test_portal_and_broker_routes_render(self):
        for route_name, view_func in (
            ('portal:dashboard', portal_dashboard),
            ('broker:dashboard', broker_dashboard),
        ):
            with self.subTest(route=route_name):
                response = self._get_with_resolver(route_name, view_func)
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'aria-current="page"')
