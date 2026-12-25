from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/<slug:slug>/', views.course_detail, name='course_detail'),
    path('post-login/', views.post_login, name='post_login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('students/', views.students_page, name='students'),
    path('inquiries/', views.inquiries_page, name='inquiries'),
    path('academy/', views.academy_page, name='academy'),
    path('manage-courses/', views.admin_courses, name='admin_courses'),
]