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
@login_not_required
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



#  ============================== In progess 

def branches(request):
    """
    Handles the HTTP request for the branches page.

    Args:
        request (HttpRequest): The HTTP request object.

    Returns:
        HttpResponse: The rendered branches page.
    """
    return render(request, 'admin_dashboard/pages/branch/branches.html')

def manage_branch(request):
    return render(request, 'admin_dashboard/pages/branch/manage_branch.html')

@login_not_required
def get_branches(request):
    """
    Retrieve a list of branches, optionally filtered by a search query.

    Args:
        request (HttpRequest): The HTTP request object containing GET parameters.

    Returns:
        JsonResponse: A JSON response containing a list of branches. Each branch is represented as a dictionary with the following keys:
            - id (uuid): The ID of the branch.
            - name (str): The name of the branch.
            - location (str): The location of the branch.
            - phone (str): The phone number of the branch.
            # - manager (str): The full name of the branch manager (currently commented out).

    The branches can be filtered by a search query that matches the branch name, location, or phone number.
    """
    search_query = request.GET.get('search', '')

    branches = Branch.objects.all()

    if search_query:
        branches = branches.filter(
            Q(name__icontains=search_query) |
            Q(location__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
   
    branches_list = [{
        'id': branch.id,
        'name': branch.name,
        'location': branch.location,
        'phone': branch.phone,
        # 'manager': branch.manager.get_full_name()
    } for branch in branches]

    return JsonResponse({'branches': branches_list})


@require_POST
def create_update_branch(request):
    """
    Handles the creation and updating of a branch.

    This view function processes POST requests to either create a new branch or update an existing one.
    It expects the following POST parameters:
        - branch_id (optional): The ID of the branch to update. If not provided, a new branch will be created.
        - name: The name of the branch.
        - location: The location of the branch.
        - phone: The phone number of the branch.

    Returns:
        JsonResponse: A JSON response indicating the success or failure of the operation.
        - On success: {'success': True, 'message': 'Branch created/updated successfully'}
        - On failure: {'success': False, 'message': 'Error message'}

    Raises:
        Exception: If any error occurs during the creation or updating process, a 500 status code is returned with the error message.
    """

    branch_id = request.POST.get('branch_id')
    name = request.POST.get('name')
    location = request.POST.get('location')
    phone = request.POST.get('phone')
    # manager_id = request.POST.get('manager_id')

    # Validate data
    if not name or not location or not phone:
        return JsonResponse({'success': False, 'message': 'All fields are required'}, status=400)

    try:
        # Create the branch
        if branch_id:
            branch = get_object_or_404(Branch, id=branch_id)
            branch.name = name
            branch.location = location
            branch.phone = phone
            # branch.manager = manager
            branch.save()
            message = 'Branch updated successfully'

        else:

            Branch.objects.create(name=name, location=location, phone=phone)
        
            message = 'Branch created successfully'
            
        return JsonResponse({'success': True, 'message': message})
    
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)



@require_POST
def delete_branch(request):
    """
    Deletes a branch based on the branch_id provided in the POST request.
    
    Args:
        request (HttpRequest): The HTTP request object containing the POST data.

    Returns:
        JsonResponse: A JSON response indicating the success or failure of the deletion operation.
            - If the branch is successfully deleted, returns {'success': True, 'message': 'Branch deleted successfully'}.
            - If the branch does not exist, returns {'success': False, 'message': 'Branch does not exist'} with a 404 status code.
            - If an unexpected error occurs, returns {'success': False, 'message': str(e)} with a 500 status code.
    """
    branch_id = request.POST.get('record_id')

    try:
        branch = get_object_or_404(Branch, id=branch_id)
        branch.delete()

    except Branch.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Branch does not exist'}, status=404)
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)



    return JsonResponse({'success': True, 'message': 'Branch deleted successfully'})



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


# yet to be implemented 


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





# Manage Services
def manage_services(request):
    return render(request, 'admin_dashboard/pages/manage_services.html')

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
