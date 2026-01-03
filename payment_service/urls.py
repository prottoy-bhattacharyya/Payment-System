"""
URL configuration for payment_service project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, include

handler404 = 'error_handling_app.views.handler404'
handler500 = 'error_handling_app.views.handler500'
CSRF_FAILURE_VIEW = 'error_handling_app.views.csrf_failure'


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('payment_gateway_app.urls')),
]
