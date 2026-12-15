from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

User = get_user_model()


class WebAdminTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.student = User.objects.create_user(username='wa_student', password='Password123!')
        self.admin = User.objects.create_user(username='wa_admin', password='Password123!', is_staff=True)

    def test_web_admin_page_renders(self):
        res = self.client.get('/web-admin/')
        self.assertEqual(res.status_code, 200)
        html = res.content.decode()
        self.assertIn('admin-auth-notice', html)
        self.assertIn('new-course-dialog', html)

    def test_web_admin_summary_permissions(self):
        # Unauthenticated -> 401
        self.assertEqual(self.client.get('/api/web-admin/summary/').status_code, status.HTTP_401_UNAUTHORIZED)

        # Non-staff student -> 403
        self.client.force_authenticate(user=self.student)
        self.assertEqual(self.client.get('/api/web-admin/summary/').status_code, status.HTTP_403_FORBIDDEN)

        # Staff admin -> 200
        self.client.force_authenticate(user=self.admin)
        res = self.client.get('/api/web-admin/summary/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertTrue(res.json()['success'])
        self.assertIn('counts', res.json()['data'])
