from django.urls import path
from . import views

app_name = 'barber'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('appointments/', views.appointments, name='appointments'),
    path('earnings/', views.earnings, name='earnings'),
    path('leave-requests/', views.leave_requests, name='leave_requests'),
    path('reviews/', views.reviews, name='reviews'),
    path('schedule/', views.schedule, name='schedule'),
    path('profile/', views.profile, name='profile'),
    path('profile-setting/', views.profile_settings, name='profile_settings'),
]
