from django.shortcuts import render
from core_app.models import Branch, BranchService, Service
from barber_dashboard.models import StylistProfile

# Step 1: Select Location
def step_location(request):
    branches = Branch.objects.all()
    # branches = Branch.objects.filter(is_active=True)
    context = {"branches": branches}
    return render(request, "booking/partials/step_location.html", context)

# Step 2: Select Stylist
def step_stylist(request):
    branch_id = request.GET.get("branch_id")

    branch = Branch.objects.get(id=branch_id)
    stylists = branch.stylists.all()
    # stylists = branch.stylists.filter(is_active=True)
    context = {"stylists": stylists}
    return render(request, "booking/partials/step_stylist.html", context)

# Step 3: Select Service
def step_service(request):
    stylist_id = request.GET.get("stylist_id")
    services = BranchService.objects.filter(is_active=True)
    context = {"services": services}
    return render(request, "booking/partials/step_service.html", context)

# Step 4: Select Date & Time
def step_datetime(request):
    stylist_id = request.GET.get("stylist_id")
    # Logic to fetch available time slots for the stylist
    context = {"available_times": ["10:00 AM", "11:00 AM", "2:00 PM"]}
    return render(request, "booking/partials/step_datetime.html", context)
