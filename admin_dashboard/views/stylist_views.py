"""
File: stylist_views.py

Description:
    This file contains views for managing the "Stylist" entity in the admin dashboard.
    The views support functionalities such as:
    - Rendering templates for stylist-related pages.
    - Retrieving stylist details and lists (including search functionality).
    - Creating, updating, and deleting stylist profiles using JSON-based API endpoints.
    - Validation for input data related to stylists.

Dependencies:
    - Models: `StylistProfile`, `Branch`, `User`.
    - Utilities: Django's `render`, `get_object_or_404`, `JsonResponse`, and transaction handling.
    - Validation: `validate_stylist_data` for input data integrity.
"""

from admin_dashboard.validation.stylist import validate_stylist_data
from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST
from barber_dashboard.models import StylistProfile
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from core_app.models import Branch
from django.db import transaction
from django.utils import timezone
from django.db.models import Q

User = get_user_model()

def stylists(request):
    """
    Renders the list page for stylists.

    Template: admin_dashboard/pages/people/stylist/list_stylists.html
    Purpose:
        - Displays a dashboard page where administrators can view and manage all stylists.

    Returns:
        - Rendered HTML page for stylist management.
    """
    branches = Branch.objects.all()
    return render(request, 'admin_dashboard/pages/people/stylist/list_stylists.html', {'branches': branches})


def get_stylists(request):
    """
    Retrieves a list of all stylists as JSON data, optionally filtered by a search query.

    Purpose:
        - Provides a JSON endpoint to fetch stylist details for display in the admin dashboard.

    Query Parameters:
        - search (str, optional): A string to filter stylists by name, email, phone, or branch.

    Returns:
        - JsonResponse: A JSON object containing a list of stylists with their details.
    """
    search = request.GET.get('search', None)

    stylists = StylistProfile.objects.select_related('user', 'branch').all()

    if search:
        stylists = stylists.filter(
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(user__email__icontains=search) |
            Q(user__phone_number__icontains=search) |
            Q(branch__name__icontains=search) 
        )

    data = [
        {
            'id': stylist.id,
            'name': stylist.get_full_name(),
            'email': stylist.user.email,
            'phone': stylist.user.phone_number,
            'branch': stylist.branch.name if stylist.branch else "Not Assigned",  
            'status': stylist.status
        }
        for stylist in stylists
    ]
    return JsonResponse({'stylists': data}, safe=False)


def get_branch_stylists(request, branch_id):
    """
    Retrieves a list of stylists for a specific branch as JSON data, optionally filtered by a search query.

    Purpose:
        - Provides a JSON endpoint to fetch stylist details for a specific branch.

    Args:
        - branch_id (uuid): The ID of the branch to filter stylists.

    Query Parameters:
        - search (str, optional): A string to filter stylists by name, email, or phone.

    Returns:
        - JsonResponse: A JSON object containing a list of stylists for the specified branch.
    """
    search = request.GET.get('search', None)

    stylists = StylistProfile.objects.select_related('user', 'branch').filter(branch_id=branch_id)

    if search:
        stylists = stylists.filter(
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(user__email__icontains=search) |
            Q(user__phone_number__icontains=search) 
        )
    data = [
        {
            'id': stylist.id,
            'name': stylist.get_full_name(),
            'email': stylist.user.email,
            'phone': stylist.user.phone_number,
            'experience_level': stylist.get_experience_level_display(),
            'status': stylist.status
        }
        for stylist in stylists
    ]
    return JsonResponse({'stylists': data}, safe=False)



@require_POST
@transaction.atomic
def add_stylist(request):
    """
    Creates a new stylist based on the POST request data.

    Purpose:
        - Handles the creation of a new stylist with validation, user creation, and optional branch assignment.

    POST Parameters:
        - first_name (str): First name of the stylist (required).
        - last_name (str): Last name of the stylist (required).
        - email (str): Email of the stylist (required).
        - phone_number (str): Phone number of the stylist (required).
        - experience_level (str): Experience level of the stylist (required).
        - branch_id (int, optional): ID of the branch to assign the stylist to.

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
            - errors (dict, optional): Validation errors, if any.
    """
    try:
        # Collect input data
        data = {
            'first_name': request.POST.get('first_name'),
            'last_name': request.POST.get('last_name'),
            'email': request.POST.get('email'),
            'phone_number': request.POST.get('phone_number'),
            'experience_level': request.POST.get('experience_level'),
        }

        branch_id = request.POST.get('branch_id', None)

        # Validate input data
        is_valid, errors = validate_stylist_data(data)
        if not is_valid:
            return JsonResponse({'success': False, 'errors': errors})

        # Database operations (atomic section)
        user = User.objects.create_user(
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            phone_number=data['phone_number'],
            user_type='stylist'
        )

        stylist = StylistProfile.objects.create(
            user=user,
            experience_level=data['experience_level'],
            hire_date=timezone.now(),
        )

        if branch_id:
            branch = get_object_or_404(Branch, id=branch_id)
            stylist.branch = branch
            stylist.save()

   
    except Exception as e: 
        return JsonResponse({'success': False, 'message': 'An unexpected error occurred: ' + str(e)}, status=500)

    return JsonResponse({'success': True, 'message': 'Stylist added successfully.'})



def stylist_profile(request, stylist_id):
    """
    Renders the profile page for a specific stylist.

    Template: admin_dashboard/pages/people/stylist/stylist_profile.html
    Purpose:
        - Displays detailed information about a specific stylist.

    Args:
        - stylist_id (uuid): The ID of the stylist to fetch.

    Returns:
        - Rendered HTML page with stylist details in context.
    """
    stylist = get_object_or_404(
        StylistProfile.objects.select_related('user', 'branch'),
        id=stylist_id
    )
    return render(request, 'admin_dashboard/pages/people/stylist/stylist_profile.html', {'stylist': stylist})


@require_POST
def delete_stylist(request):
    """
    Deletes a stylist based on the stylist_id provided in the POST request.

    Purpose:
        - Handles deletion of a stylist and their associated user account.

    POST Parameters:
        - record_id (uuid): The ID of the stylist to delete.

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
    """
    try:
        stylist_id = request.POST.get('record_id')
        stylist = get_object_or_404(StylistProfile, id=stylist_id)
        stylist.user.delete()
    
    except StylistProfile.DoesNotExist:
        return JsonResponse({'success': False,'message': 'Stylist not found.'}, status=404)
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'success': True, 'message': 'Stylist deleted successfully.'})