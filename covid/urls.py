from django.urls import path
from . import views

urlpatterns = [
    # Public routes
    path('', views.home, name='home'),
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    
    # User routes
    path('dashboard/', views.user_dashboard, name='dashboard'),
    path('book-test/', views.book_test, name='book_test'),
    path('view-report/', views.view_report, name='view_report'),
    path('notifications/', views.view_notifications, name='notifications'),
    
    # Admin routes
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('phlebotomist/', views.manage_phlebotomist, name='manage_phlebotomist'),
    path('assign-test/<int:test_id>/', views.assign_test, name='assign_test'),
    path('generate-report/', views.generate_report, name='generate_report'),
]

