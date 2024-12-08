from django.shortcuts import render

# Barber Dashboard Overview
def dashboard(request):
    return render(request, 'barber/pages/dashboard.html')

# Manage Appointments
def appointments(request):
    return render(request, 'barber/pages/appointments.html')

# View Earnings
def earnings(request):
    return render(request, 'barber/pages/earnings.html')

# Leave Requests
def leave_requests(request):
    return render(request, 'barber/pages/leave_requests.html')

# Customer Reviews
def reviews(request):
    return render(request, 'barber/pages/reviews.html')

# Schedule Management
def schedule(request):
    return render(request, 'barber/pages/schedule.html')

# Profile Settings
def profile(request):
    return render(request, 'barber/pages/profile.html')
# Profile Settings
def profile_settings(request):
    return render(request, 'barber/pages/profile_settings.html')
