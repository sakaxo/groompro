from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.urls import reverse

User = get_user_model()


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)

            if user.is_superadmin() or user.is_staff_member():
                url = reverse('admin_app:dashboard')
                return JsonResponse({'success': True, 'redirect_url': url})
            
            elif user.is_stylist():
                url = reverse('stylist:dashboard')
                return JsonResponse({'success': True, 'redirect_url': url})
            
            else:
                url = reverse('customer:dashboard')
                return JsonResponse({'success': True, 'redirect_url': url})

            
        else:
            return JsonResponse({'success': False, 'message': 'Invalid email or password'})
        
    return render(request, 'pages/login.html')


def password_reset_view(request):
    return render(request, 'pages/password_reset.html')

def sign_up_view(request):
    return render(request, 'pages/sign_up.html')


def create_password_view(request):
    return render(request, 'pages/create_password.html')


def logout_view(request):
    logout(request)

    return redirect('auth_app:login')