from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create-ticket/', views.create_ticket, name='create_ticket'),
    path('my-tickets/', views.my_tickets, name='my_tickets'),
    path('all-tickets/', views.all_tickets, name='all_tickets'),
    path('assign-ticket/<int:ticket_id>/', views.assign_ticket, name='assign_ticket'),
    path('update-ticket-status/<int:ticket_id>/', views.update_ticket_status, name='update_ticket_status'),
    path('ticket-details/<int:ticket_id>/',views.ticket_details,name='ticket_details'),
    path('users/', views.users_list, name='users_list'),
    path('agents/', views.agents_list, name='agents_list'),
    path('analytics/',views.analytics, name='analytics'),
    path('settings/', views.settings_page, name='settings_page'),
    path('solutions/<int:ticket_id>/', views.solution_portal, name='solution_portal'),
    
]