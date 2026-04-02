from django.urls import path
from . import views

urlpatterns = [
    path('student/<str:student_id>/', views.get_unified_student_profile, name='unified-student-profile'),
]