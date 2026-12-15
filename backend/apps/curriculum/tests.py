from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from apps.core.contracts import PublishStatus
from .models import Course, Module

User = get_user_model()


class CurriculumTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.student = User.objects.create_user(username='curr_student', password='Password123!')
        self.admin = User.objects.create_user(username='curr_admin', password='Password123!', is_staff=True)
        self.published = Course.objects.create(
            title='Algorithms',
            slug='algorithms',
            description='Core CS course',
            status=PublishStatus.PUBLISHED,
        )
        Module.objects.create(course=self.published, title='Sorting', order=1)
        Course.objects.create(
            title='Draft Course',
            slug='draft-course',
            status=PublishStatus.DRAFT,
        )

    def test_curriculum_page_renders_published_courses(self):
        res = self.client.get('/curriculum/')
        self.assertEqual(res.status_code, 200)
        html = res.content.decode()
        self.assertIn('Algorithms', html)
        self.assertNotIn('Draft Course', html)

    def test_curriculum_api_public_list_and_admin_create(self):
        res = self.client.get('/api/curriculum/courses/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        results = res.json()['results']
        self.assertEqual([c['slug'] for c in results], ['algorithms'])

        # Anonymous & non-admin cannot create
        unauth_post = self.client.post('/api/curriculum/courses/', {'title': 'OS', 'slug': 'os'})
        self.assertEqual(unauth_post.status_code, status.HTTP_401_UNAUTHORIZED)

        self.client.force_authenticate(user=self.student)
        student_post = self.client.post('/api/curriculum/courses/', {'title': 'OS', 'slug': 'os'})
        self.assertEqual(student_post.status_code, status.HTTP_403_FORBIDDEN)

        # Admin can create
        self.client.force_authenticate(user=self.admin)
        admin_post = self.client.post(
            '/api/curriculum/courses/',
            {'title': 'Operating Systems', 'slug': 'operating-systems', 'status': PublishStatus.PUBLISHED},
            format='json',
        )
        self.assertEqual(admin_post.status_code, status.HTTP_201_CREATED)
