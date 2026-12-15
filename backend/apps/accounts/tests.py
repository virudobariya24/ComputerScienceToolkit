from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

User = get_user_model()


class AccountsAndJWTTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='jwt_user', password='Password123!')

    def test_jwt_login_success_and_refresh(self):
        res = self.client.post(
            '/api/auth/token/',
            {'username': 'jwt_user', 'password': 'Password123!'},
            format='json',
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        tokens = res.json()
        self.assertIn('access', tokens)
        self.assertIn('refresh', tokens)

        refresh_res = self.client.post(
            '/api/auth/token/refresh/',
            {'refresh': tokens['refresh']},
            format='json',
        )
        self.assertEqual(refresh_res.status_code, status.HTTP_200_OK)
        self.assertIn('access', refresh_res.json())

        # Authenticated /api/accounts/me/ GET & PATCH
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + tokens['access'])
        me_res = self.client.get('/api/accounts/me/')
        self.assertEqual(me_res.status_code, status.HTTP_200_OK)
        self.assertEqual(me_res.json()['data']['username'], 'jwt_user')

        patch_res = self.client.patch('/api/accounts/me/', {'bio': 'CS student'}, format='json')
        self.assertEqual(patch_res.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_res.json()['data']['bio'], 'CS student')

    def test_jwt_login_and_me_error_cases(self):
        bad_login = self.client.post(
            '/api/auth/token/',
            {'username': 'jwt_user', 'password': 'wrong'},
            format='json',
        )
        self.assertEqual(bad_login.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertFalse(bad_login.json()['success'])

        missing_fields = self.client.post('/api/auth/token/', {}, format='json')
        self.assertEqual(missing_fields.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(missing_fields.json()['success'])

        unauth_me = self.client.get('/api/accounts/me/')
        self.assertEqual(unauth_me.status_code, status.HTTP_401_UNAUTHORIZED)
