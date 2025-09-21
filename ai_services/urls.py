from django.urls import path
from . import views

urlpatterns = [
    path('categorize/', views.categorize_complaint, name='ai_categorize'),
    path('verify-image/', views.verify_image, name='ai_verify_image'),
    path('chatbot/', views.chatbot, name='ai_chatbot'),
    path('translate/', views.translate_text, name='ai_translate'),
    path('priority/', views.calculate_priority, name='ai_priority'),
]

