from django.urls import path
from . import views

urlpatterns = [
    path('analyze/', views.analyze_ticket, name='analyze_ticket'),
    path('chat/', views.support_chat, name='support_chat'),
]