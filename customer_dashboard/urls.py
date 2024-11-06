from django.urls import path
from . import views

app_name = 'customer'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('book-appointment/', views.book_appointment, name='book_appointment'),
    path('appointments/', views.appointments, name='appointments'),
    path('stylists/', views.stylists, name='stylists'),
    path('reviews/', views.reviews, name='reviews'),
    path('payments/', views.payments, name='payments'),
    path('profile/', views.profile, name='profile'),
]
