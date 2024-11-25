from django.urls import path
from . import views

app_name = 'auth_app'

urlpatterns = [
    path('create-account/', views.sign_up_view, name='sign_up'),
    path('login/', views.login_view, name='login'),
    path('password-reset/', views.password_reset_view, name='password_reset'),
    path('create-new-password/', views.create_password_view, name='create_password'),
    path('logout/', views.logout_view, name='logout'),
]
