from django.views.decorators.http import require_GET, require_POST
from django.shortcuts import render, get_object_or_404
from core_app.models import Branch, Service, Appointment
from auth_app.models import CustomUser
from django.db.models import Q
from barber_dashboard.models import StylistProfile


from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import ValidationError

from admin_dashboard.validation.staff_users import validate_user_data
from django.contrib.auth import get_user_model


User = get_user_model()

# Dashboard
def dashboard(request):
    """ Dashboard view """

    total_users = CustomUser.objects.filter(user_type='staff').count()

    total_stylists = StylistProfile.objects.count()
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
def customers(request):
    return render(request, 'admin_dashboard/pages/customers.html')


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
