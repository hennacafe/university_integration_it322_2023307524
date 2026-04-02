"""
URL configuration for university_integration project.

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
from django.urls import include, path 
from rest_framework.routers import DefaultRouter

from student_app.views import StudentViewSet
from library_app.views import LibraryRecordViewSet
from payment_app.views import PaymentRecordViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'library-records', LibraryRecordViewSet)
router.register(r'payment-records', PaymentRecordViewSet)



urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/integration/', include('integration_hub.urls')),
]

