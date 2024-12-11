from django.shortcuts import render
from django.conf import settings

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
    stylist = request.user.stylist_profile
    return render(request, 'barber/pages/profile/profile.html',{"stylist": stylist})
# Profile Settings
def profile_settings(request):    

    context ={
        "stylist":request.user.stylist_profile,
        "all_specialties": settings.SALON_SPECIALTIES
    }
    return render(request, 'barber/pages/profile/profile_settings.html', context )
