from django.shortcuts import render

# Branch Manager Dashboard Overview
def dashboard(request):
    return render(request, 'branch_manager/pages/dashboard.html')

# Manage Stylists
def manage_stylists(request):
    return render(request, 'branch_manager/pages/manage_stylists.html')

# Appointments Management
def appointments(request):
    return render(request, 'branch_manager/pages/appointments.html')

# Service Management
def services(request):
    return render(request, 'branch_manager/pages/services.html')

# Payroll
def payroll(request):
    return render(request, 'branch_manager/pages/payroll.html')

# Reports
def reports(request):
    return render(request, 'branch_manager/pages/reports.html')

# Settings
def settings(request):
    return render(request, 'branch_manager/pages/settings.html')
