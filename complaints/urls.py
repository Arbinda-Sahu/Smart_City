from django.urls import path
from . import views

urlpatterns = [
    # Categories
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    
    # Complaints
    path('', views.ComplaintListView.as_view(), name='complaint_list'),
    path('create/', views.ComplaintCreateView.as_view(), name='complaint_create'),
    path('<int:pk>/', views.ComplaintDetailView.as_view(), name='complaint_detail'),
    path('my-complaints/', views.my_complaints, name='my_complaints'),
    
    # Complaint Updates
    path('<int:complaint_id>/updates/', views.ComplaintUpdateView.as_view(), name='complaint_update'),
    path('<int:complaint_id>/rate/', views.ComplaintRatingView.as_view(), name='complaint_rate'),
    
    # Official Actions
    path('<int:complaint_id>/assign/', views.assign_complaint, name='assign_complaint'),
    path('<int:complaint_id>/update-status/', views.update_complaint_status, name='update_status'),
    
    # Analytics
    path('analytics/', views.complaint_analytics, name='complaint_analytics'),
]

