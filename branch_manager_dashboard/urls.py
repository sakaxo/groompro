from django.urls import path
from . import views

app_name = 'branch_manager'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('stylists/', views.manage_stylists, name='stylists'),
    path('appointments/', views.appointments, name='appointments'),
    path('services/', views.services, name='services'),
    path('payroll/', views.payroll, name='payroll'),
    path('reports/', views.reports, name='reports'),
    path('settings/', views.settings, name='settings'),
]
