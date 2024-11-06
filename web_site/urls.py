from django.urls import path
from . import views

app_name = 'web_site'

urlpatterns = [
    path('', views.home, name='home'),
   
]
