from django.urls import path
from . import views

app_name = 'secretary'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('appointments/', views.appointments, name='appointments'),
    path('customers/', views.customers, name='customers'),
    path('check-in-out/', views.check_in_out, name='check_in_out'),
    path('messages/', views.messages, name='messages'),
    path('settings/', views.settings, name='settings'),
]
