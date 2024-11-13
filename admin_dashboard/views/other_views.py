from django.views.decorators.http import require_GET, require_POST
from django.shortcuts import render, get_object_or_404, redirect
from core_app.models import Branch, Service, Appointment
from django.contrib.auth import get_user_model
from login_required import login_not_required
from auth_app.models import CustomUser
from django.http import JsonResponse
from django.shortcuts import render
from django.contrib import messages
from django.db.models import Q


User = get_user_model()

# Dashboard
# @login_not_required
def dashboard(request):
    """ Dashboard view """

    total_users = CustomUser.objects.count()
    total_stylists = CustomUser.objects.filter(role='barber').count()
    total_branches = Branch.objects.count()
    total_services = Service.objects.count()
    total_appointments = Appointment.objects.count()

    context = {
        'total_users': total_users,
        'total_stylists': total_stylists,
        'total_branches': total_branches,
        'total_services': total_services,
        'total_appointments': total_appointments,
    }

    return render(request, 'admin_dashboard/pages/dashboard.html', context)



# Manage Customers
def manage_customers(request):
    context = {'role': 'customer'}
    return render(request, 'admin_dashboard/pages/manage_people.html', context)

# Manage Managers
def manage_managers(request):
    context = {'role': 'branch_manager'}
    return render(request, 'admin_dashboard/pages/manage_people.html', context)

# Manage Stylists
def manage_stylists(request):
    context = {'role': 'barber'}
    return render(request, 'admin_dashboard/pages/manage_people.html', context)


@require_GET
def get_users_by_role(request):
    role = request.GET.get('role', None)
    search = request.GET.get('search', '')

    if not role:
        return JsonResponse({'error': 'Role parameter is required'}, status=400)

    # Filter users by role and search query
    users = User.objects.filter(role=role).filter(
        Q(first_name__icontains=search) |
        Q(last_name__icontains=search) |
        Q(email__icontains=search)
    )

    # Prepare user data with human-readable role
    users_list = [{
        'id': user.id,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'email': user.email,
        'role': user.get_role_display(),  # Human-readable role
        'is_active': user.is_active
    } for user in users]

    return JsonResponse({'users': users_list})




@require_POST
def delete_user(request):
    """ Delete a user """

    user_id = request.POST.get('user_id')

    if not user_id:
        return JsonResponse({'success': False, 'message': 'User ID is required'}, status=400)

    try:
        user = User.objects.get(id=user_id)
        user.delete()
        return JsonResponse({'success': True, 'message': 'User deleted successfully'})
    
    except User.DoesNotExist:
        return JsonResponse({'success': True, 'message': 'User does not exist'}, status=404)
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)




# Add/Edit/Delete Users (without Django forms)
def add_user(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        role = request.POST.get('role')
        password = request.POST.get('password')

        user = User(first_name=first_name, last_name=last_name, email=email, role=role)
        user.set_password(password)
        user.save()

        messages.success(request, 'User added successfully!')
        return redirect('manage_customers')  # Redirect to customers by default
    
    return render(request, 'admin_dashboard/pages/add_user.html')

def edit_user(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if request.method == 'POST':
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.role = request.POST.get('role')

        if request.POST.get('password'):
            user.set_password(request.POST.get('password'))

        user.save()
        messages.success(request, 'User updated successfully!')
        return redirect('manage_customers')  # Redirect to customers by default
    
    context = {'user': user}
    return render(request, 'admin_dashboard/pages/edit_user.html', context)



# Appointments Management
def appointments(request):
    return render(request, 'admin_dashboard/pages/appointments.html')

# Leave Management
def leave_management(request):
    return render(request, 'admin_dashboard/pages/leave_management.html')

# Payroll Settings
def payroll_settings(request):
    return render(request, 'admin_dashboard/pages/payroll_settings.html')

# Payroll Reports
def payroll_reports(request):
    return render(request, 'admin_dashboard/pages/payroll_reports.html')

# Generate Payslips
def generate_payslips(request):
    return render(request, 'admin_dashboard/pages/generate_payslips.html')

# Appointment Reports
def appointment_reports(request):
    return render(request, 'admin_dashboard/pages/appointment_reports.html')

# Earnings Reports
def earnings_reports(request):
    return render(request, 'admin_dashboard/pages/earnings_reports.html')

# Staff Performance Reports
def staff_performance(request):
    return render(request, 'admin_dashboard/pages/staff_performance.html')

# System Settings
def settings(request):
    return render(request, 'admin_dashboard/pages/settings.html')
