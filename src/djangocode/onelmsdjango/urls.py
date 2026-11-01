"""
URL configuration for onelmsdjango project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
import lms_integrations.views as lmsviews
from django.urls import include, path



urlpatterns = [
    path('', include('onelms_app.urls')),
    path('accounts/', include('accounts.urls')),
    path('assignments/', include('assignments.urls')),
    path('lms/', include('lms_integrations.urls')),
    path('admin/', admin.site.urls),

    path('auth/', include('allauth.urls')),
    # path('_allauth/', include('allauth.headless.urls')),
    path('jwt-allauth/', include('jwt_allauth.urls')),
    path('login/google/callback', lmsviews.syncGoogleData),
]
