# from django.shortcuts import render, redirect
# from django.http import JsonResponse
# from django.contrib.auth import login, authenticate
# from django.contrib.auth.forms import AuthenticationForm
# from .forms import CustomUserCreationForm
# from .models import CustomUser

# # User Registration View with AJAX
# def register(request):
#     if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         form = CustomUserCreationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return JsonResponse({'success': True, 'redirect_url': '/email-verification/'})
#         else:
#             return JsonResponse({'success': False, 'errors': form.errors})
#     return render(request, 'auth_app/register.html')

# # User Login View with AJAX
# def user_login(request):
#     if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         form = AuthenticationForm(request, data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             if user.is_fully_verified():
#                 login(request, user)
#                 return JsonResponse({'success': True, 'redirect_url': '/'})
#             else:
#                 return JsonResponse({'success': False, 'errors': {'non_field_errors': ['Please verify your email and phone.']}})
#         else:
#             return JsonResponse({'success': False, 'errors': form.errors})
#     return render(request, 'auth_app/login.html')

# # Email Verification Notice
# def email_verification_notice(request):
#     return render(request, 'auth_app/email_verification_notice.html')

# # Verify Email View with AJAX
# def verify_email(request, token):
#     try:
#         user = CustomUser.objects.get(email_verification_token=token)
#         user.email_verified = True
#         user.email_verification_token = ''
#         user.save()
#         return JsonResponse({'success': True, 'message': 'Email verified successfully.'})
#     except CustomUser.DoesNotExist:
#         return JsonResponse({'success': False, 'message': 'Invalid verification token.'})

# # Phone Verification View with AJAX
# def verify_phone(request):
#     if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         code = request.POST.get('code')
#         user = request.user
#         if user.phone_verification_code == code:
#             user.phone_verified = True
#             user.phone_verification_code = ''
#             user.save()
#             return JsonResponse({'success': True, 'redirect_url': '/'})
#         else:
#             return JsonResponse({'success': False, 'errors': {'code': 'Invalid verification code.'}})
#     return render(request, 'auth_app/verify_phone.html')

# # Resend Verification Email with AJAX
# def resend_verification_email(request):
#     if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         send_verification_email(request.user, request)
#         return JsonResponse({'success': True, 'message': 'Verification email resent.'})
#     return JsonResponse({'success': False, 'message': 'Invalid request.'})
