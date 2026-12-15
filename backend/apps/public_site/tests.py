from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from apps.core.contracts import PublishStatus
from .models import PublicAnnouncement


class PublicSiteTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        PublicAnnouncement.objects.create(
            title='Published Update',
            slug='published-update',
            summary='Visible publicly',
            status=PublishStatus.PUBLISHED,
        )
        PublicAnnouncement.objects.create(
            title='Draft Update',
            slug='draft-update',
            summary='Hidden draft',
            status=PublishStatus.DRAFT,
        )

    def test_public_pages_render_common_and_responsive_components(self):
        home_res = self.client.get('/')
        self.assertEqual(home_res.status_code, 200)
        home_html = home_res.content.decode()
        self.assertIn('brand-lockup', home_html)
        self.assertIn('nav-toggle', home_html)
        self.assertIn('footer-grid', home_html)
        self.assertIn('common-table', home_html)
        self.assertIn('arch-dialog', home_html)

        login_res = self.client.get('/login/')
        self.assertEqual(login_res.status_code, 200)
        login_html = login_res.content.decode()
        self.assertIn('jwt-login-form', login_html)
        self.assertIn('input-icon', login_html)
        self.assertIn('auth-animate-in', login_html)

    def test_no_setup_or_health_endpoints_exist(self):
        for path in ['/setup/', '/api/setup/', '/health/', '/api/health/']:
            res = self.client.get(path)
            self.assertEqual(res.status_code, 404)

    def test_public_overview_api_returns_only_published(self):
        res = self.client.get('/api/public/overview/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        body = res.json()
        self.assertTrue(body['success'])
        titles = [a['title'] for a in body['data']['announcements']]
        self.assertEqual(titles, ['Published Update'])
