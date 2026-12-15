from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from apps.core.contracts import PublishStatus
from apps.curriculum.models import Course
from .models import UserEnrollment

User = get_user_model()


class UserPanelTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='panel_user', password='Password123!')
        self.course = Course.objects.create(
            title='DBMS',
            slug='dbms',
            status=PublishStatus.PUBLISHED,
        )
        UserEnrollment.objects.create(user=self.user, course=self.course, progress_percent=40)

    def test_panel_page_hides_admin_link_and_shows_auth_prompt(self):
        res = self.client.get('/panel/')
        self.assertEqual(res.status_code, 200)
        html = res.content.decode()
        self.assertIn('auth-notice-box', html)
        self.assertIn('data-admin-only', html)
        self.assertIn('My Dashboard', html)

    def test_user_panel_api_requires_auth_and_returns_enrollments(self):
        unauth = self.client.get('/api/user-panel/me/')
        self.assertEqual(unauth.status_code, status.HTTP_401_UNAUTHORIZED)

        self.client.force_authenticate(user=self.user)
        authed = self.client.get('/api/user-panel/me/')
        self.assertEqual(authed.status_code, status.HTTP_200_OK)
        data = authed.json()['data']
        self.assertEqual(data['username'], 'panel_user')
        self.assertEqual(len(data['enrollments']), 1)
        self.assertEqual(data['enrollments'][0]['course_slug'], 'dbms')
