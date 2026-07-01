from django.urls import path
from . import views

urlpatterns = [
    # Test endpoint
    path('test/', views.test_api, name='test_api'),
    
    # Student endpoints
    path('students/', views.get_students, name='get_students'),
    path('students/<int:student_id>/', views.get_student, name='get_student'),
    path('students/create/', views.create_student, name='create_student'),
    path('students/<int:student_id>/update/', views.update_student, name='update_student'),
    path('students/<int:student_id>/delete/', views.delete_student, name='delete_student'),
    path('students/search/', views.search_students, name='search_students'),
    path('students/stats/', views.get_stats, name='get_stats'),
    path('students/delete-all/', views.delete_all_students, name='delete_all_students'),
]