"""Root URL configuration for ComputerScienceToolKit (backend/config)."""
from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    # JWT Auth endpoints
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # App APIs
    path('api/accounts/', include('apps.accounts.api_urls')),
    path('api/public/', include('apps.public_site.api_urls')),
    path('api/curriculum/', include('apps.curriculum.api_urls')),
    path('api/user-panel/', include('apps.user_panel.api_urls')),
    path('api/web-admin/', include('apps.web_admin.api_urls')),
    # Template pages
    path('curriculum/', include('apps.curriculum.urls')),
    path('panel/', include('apps.user_panel.urls')),
    path('web-admin/', include('apps.web_admin.urls')),
    path('', include('apps.public_site.urls')),
]
