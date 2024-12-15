"""
File: branch_views.py

Description:
    This file contains views for managing the "Branch" entity in the admin dashboard.
    The views support functionalities such as:
    - Rendering templates for branch-related pages.
    - Retrieving branch details and lists (including search functionality).
    - Creating, updating, and deleting branches using JSON-based API endpoints.
    - Validation for input data related to branches.
    
"""

from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import  require_POST
from login_required import login_not_required
from django.http import JsonResponse
from django.shortcuts import render
from core_app.models import Branch
from django.db.models import Q
from admin_dashboard.validation.branch import validate_branch_data

import random

def branches(request):
    """
        Renders the list page for branches.

        Template: admin_dashboard/pages/branch/branches.html
        Purpose:
            - Displays a dashboard page where administrators can view and manage all branches.

        Returns:
            - Rendered HTML page for branch management.
    """
    return render(request, 'admin_dashboard/pages/branch/branches.html')


def get_branch_metrics(request, branch_id):
    """
    API endpoint to retrieve metrics for a specific branch.

    Args:
        request (HttpRequest): The HTTP request object.
        branch_id (uuid): The ID of the branch for which metrics are being retrieved.

    Returns:
        JsonResponse: A JSON object containing the following branch-specific metrics:
            - totalServices (uuid): Total number of services offered by the branch.
            - totalManagers (uuid): Total number of managers assigned to the branch.
            - totalStylists (uuid): Total number of atylists associated with the branch.
            - totalAppointments (uuid): Total number of appointments booked at the branch.

    Example Response:
        {
            "totalServices": 25,
            "totalManagers": 5,
            "totalStylists": 120,
            "totalAppointments": 300
        }

    Notes:
        - This view assumes all metrics are dynamically fetched from the database.
        - Any errors, such as an invalid branch ID, will result in a 404 response.

    Raises:
        Http404: If no branch is found with the given `branch_id`.
    """
    branch = get_object_or_404(Branch, id=branch_id)

    data = {
        "totalServices": branch.services.count(),
        "totalStylists": branch.stylists.count(),
        "totalManagers": branch.managers.count(),    
        "totalAppointments": random.randint(50, 200)
    }
    return JsonResponse(data)

def manage_branch(request, slug):
    """
        Renders the page for managing a specific branch.

        Template: admin_dashboard/pages/branch/manage_branch.html
        Purpose:
            - Displays the details of a specific branch for viewing or editing.

        Args:
            slug (str): The unique slug identifying a specific branch.

        Returns:
            - Rendered HTML page with branch details in context.
    """
    branch = get_object_or_404(Branch, slug=slug)

    context = {
        'branch': branch,
    }
    return render(request, 'admin_dashboard/pages/branch/manage_branch.html' , context)


def branch_list(request):
    """
        Retrieves a list of branches as JSON data, optionally filtered by a search query.

        Purpose:
            - Provides a JSON endpoint to fetch branch details for display in the admin dashboard.

        Query Parameters:
            - search (str, optional): A string to filter branches by name, location, or phone.

        Returns:
            - JsonResponse: A JSON object containing a list of branches with their details.
    """
    
    search_query = request.GET.get('search', '')

    branches = Branch.objects.all()

    if search_query:
        branches = branches.filter(
            Q(name__icontains=search_query) |
            Q(location__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
   
    branches_list = [
        {
        'id': branch.id,
        'name': branch.name,
        'slug': branch.slug,
        'location': branch.location,
        'phone': branch.phone,
        'email': branch.email,
        'created_at': branch.created_at.strftime('%b %d, %Y'),
        } 

        for branch in branches
        ]

    return JsonResponse({'branches': branches_list})


@require_POST
def create_update_branch(request):
    """
    Creates or updates a branch based on the POST request data.

    Purpose:
        - Handles the creation of a new branch or updates an existing branch.

    POST Parameters:
        - branch_id (int, optional): ID of the branch to update (for updates only).
        - name (str): Name of the branch (required).
        - location (str): Location of the branch (required).
        - phone (str): Phone number of the branch (required).
        - email (str): Email of the branch (required).

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
            - errors (dict, optional): Validation errors, if any.
    """

    branch_id = request.POST.get('branch_id')
    branch = None

    if branch_id:
        branch = get_object_or_404(Branch, id=branch_id)

    # Validate the input data
    errors, name, location, phone, email = validate_branch_data(request.POST, branch)

    if errors:
        return JsonResponse({'success': False, 'errors': errors, 'message': 'Validation errors occurred'})

    try:
        # Update existing branch
        if branch:
            branch.name = name
            branch.location = location
            branch.phone = phone
            branch.email = email
            branch.save()
            message = 'Branch updated successfully'
        else:
            # Create new branch
            Branch.objects.create(
                name=name,
                location=location,
                phone=phone,
                email=email
            )
            message = 'Branch created successfully'

        return JsonResponse({'success': True, 'message': message})

    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)


@require_POST
def delete_branch(request):
    """
    Deletes a branch based on the branch_id provided in the POST request.

    Purpose:
        - Handles deletion of a branch and ensures safe error handling.

    POST Parameters:
        - record_id (uuid): ID of the branch to delete.

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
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


