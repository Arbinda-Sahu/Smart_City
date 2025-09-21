from django.urls import path
from django.views.generic import TemplateView
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', TemplateView.as_view(template_name='complaints/index.html'), name='home'),
    path('login/', views.custom_login, name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('register/', views.custom_register, name='register'),
    path('profile/', TemplateView.as_view(template_name='accounts/profile.html'), name='profile'),
    path('dashboard/', TemplateView.as_view(template_name='complaints/dashboard.html'), name='dashboard'),
    path('complaints/', TemplateView.as_view(template_name='complaints/complaint_list.html'), name='complaint_list'),
    path('complaints/create/', TemplateView.as_view(template_name='complaints/complaint_create.html'), name='complaint_create'),
    path('complaints/<int:complaint_id>/', TemplateView.as_view(template_name='complaints/complaint_detail.html'), name='complaint_detail'),
    path('officials/', TemplateView.as_view(template_name='complaints/official_dashboard.html'), name='official_dashboard'),
    path('analytics/', TemplateView.as_view(template_name='complaints/analytics.html'), name='analytics'),
]
