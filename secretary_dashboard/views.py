from django.shortcuts import render

# Secretary Dashboard Overview
def dashboard(request):
    return render(request, 'secretary/pages/dashboard.html')

# Manage Appointments
def appointments(request):
    return render(request, 'secretary/pages/appointments.html')

# Customer Contacts
def customers(request):
    return render(request, 'secretary/pages/customers.html')

# Check-In / Check-Out
def check_in_out(request):
    return render(request, 'secretary/pages/check_in_out.html')

# Messages / Notifications
def messages(request):
    return render(request, 'secretary/pages/messages.html')

# Settings
def settings(request):
    return render(request, 'secretary/pages/settings.html')
