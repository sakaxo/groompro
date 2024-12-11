from django.shortcuts import render
from django.conf import settings
from django.views.decorators.http import require_POST
from django.http import JsonResponse

# stylist Dashboard Overview
def dashboard(request):
    return render(request, 'stylist/pages/dashboard.html')

# Manage Appointments
def appointments(request):
    return render(request, 'stylist/pages/appointments.html')

# View Earnings
def earnings(request):
    return render(request, 'stylist/pages/earnings.html')

# Leave Requests
def leave_requests(request):
    return render(request, 'stylist/pages/leave_requests.html')

# Customer Reviews
def reviews(request):
    return render(request, 'stylist/pages/reviews.html')

# Schedule Management
def schedule(request):
    return render(request, 'stylist/pages/schedule.html')


# Profile Settings
def profile(request):
    stylist = request.user.stylist_profile
    return render(request, 'stylist/pages/profile/profile.html',{"stylist": stylist})
# Profile Settings
def profile_settings(request):    

    context ={
        "stylist":request.user.stylist_profile,
        "all_specialties": settings.SALON_SPECIALTIES,
        "gender_choices": settings.GENGER_CHOICES,
    }
    return render(request, 'stylist/pages/profile/profile_settings.html', context )

# update social media links
@require_POST
def update_social_media_links(request):    
    try:
        stylist = request.user.stylist_profile
        instagram = request.POST.get('instagram_handle')
        twitter = request.POST.get('twitter_handle')
        tiktok = request.POST.get('tiktok_handle')
        
        stylist.instagram_handle = instagram
        stylist.twitter_handle = twitter
        stylist.tiktok_handle = tiktok
        stylist.save()

        return JsonResponse({"success": True, "message": "Portfolio updated successfully."})
    
    except Exception as e:
        return JsonResponse({"success": False, "message": f"An error occurred: {str(e)}"})


# update personal details
@require_POST
def update_personal_details(request):
    try:
        stylist = request.user.stylist_profile
        
        # get the form data
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        gender = request.POST.get('gender')
        bio = request.POST.get('bio')
        profile_picture = request.FILES.get('profile_picture')
        profile_bg = request.FILES.get('profile_bg')
        specialities = request.POST.get('specialities')
        achievements = request.POST.get('achievements')
        priority = request.POST.get('priority')
        hourly_rate = request.POST.get('hourly_rate')
        


    except Exception as e:
        return JsonResponse({"success": False, "message": f"An error occurred: {str(e)}"})

