from django.shortcuts import render

# Customer Dashboard Overview
def dashboard(request):
    return render(request, 'customer/pages/dashboard.html')

# Book Appointment
def book_appointment(request):
    return render(request, 'customer/pages/book_appointment.html')

# My Appointments
def appointments(request):
    return render(request, 'customer/pages/appointments.html')

# My Stylists
def stylists(request):
    return render(request, 'customer/pages/stylists.html')

# My Reviews
def reviews(request):
    return render(request, 'customer/pages/reviews.html')

# Payment History
def payments(request):
    return render(request, 'customer/pages/payments.html')

# Profile Settings
def profile(request):
    return render(request, 'customer/pages/profile.html')
