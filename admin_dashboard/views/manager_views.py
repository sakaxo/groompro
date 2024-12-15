from django.shortcuts import render, get_object_or_404
from core_app.models import Branch
from branch_manager_dashboard.models import BranchManager
from django.http import JsonResponse
from django.db.models import Q, Count
from admin_dashboard.validation.branch import validate_manager_data
from django.views.decorators.http import require_POST
from django.db import transaction

from django.contrib.auth import get_user_model
User = get_user_model()


def managers(request):
    branches = Branch.objects.all()
    return render(request, 'admin_dashboard/pages/managers.html', {'branches': branches})



def get_managers(request):
    """
    Retrieves a list of all branch managers as JSON data, optionally filtered by a search query.

    Purpose:
        - Provides a JSON endpoint to fetch manager details for display in the admin dashboard.

    Query Parameters:
        - search (str, optional): A string to filter managers by name, email, phone, or branch.

    Returns:
        - JsonResponse: A JSON object containing a list of managers with their details.
    """
    search = request.GET.get('search', None)

    # Fetch all managers with their related branches and branch counts
    managers = BranchManager.objects.select_related('user').prefetch_related('branches').annotate(
        branch_count=Count('branches')
    )

    # Apply search filter if provided
    if search:
        managers = managers.filter(
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(user__email__icontains=search) |
            Q(user__phone_number__icontains=search) |
            Q(branches__name__icontains=search)
        )

    data = [
        {
            'id': manager.id,
            'name': manager.user.get_full_name(),
            'email': manager.user.email,
            'phone': manager.user.phone_number,
            'branch_count': manager.branch_count,  
            'linkedin': manager.linkedin_handle or None,  
        }
        for manager in managers
    ]
    return JsonResponse({'managers': data}, safe=False)



@require_POST
@transaction.atomic
def add_manager(request):
    """
    Creates a new branch manager based on the POST request data.

    Purpose:
        - Handles the creation of a new manager with validation, user creation, and branch assignment.

    POST Parameters:
        - first_name (str): First name of the manager (required).
        - last_name (str): Last name of the manager (required).
        - email (str): Email of the manager (required).
        - phone_number (str): Phone number of the manager (required).
        - branch_ids (list, optional): List of branch IDs to assign the manager to.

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
        }

        branch_ids = request.POST.getlist('branch_ids', [])  # Multiple branch IDs

        # Validate input data
        is_valid, errors = validate_manager_data(data)

        if not is_valid:
            return JsonResponse({'success': False, 'errors': errors})

        # Database operations (atomic section)
        user = User.objects.create_user(
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            phone_number=data['phone_number'],
            user_type='branch_manager'
        )

        manager = BranchManager.objects.create(user=user)

        if branch_ids:
            branches = Branch.objects.filter(id__in=branch_ids)
            manager.branches.set(branches)

    except Exception as e:
        return JsonResponse({'success': False, 'message': 'An unexpected error occurred: ' + str(e)}, status=500)

    return JsonResponse({'success': True, 'message': 'Manager added successfully.'})



@require_POST
def delete_manager(request):
    """
    Deletes a branch manager based on the manager_id provided in the POST request.

    Purpose:
        - Handles deletion of a branch manager and their associated user account.

    POST Parameters:
        - record_id (uuid): The ID of the manager to delete.

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
    """
    try:
        manager_id = request.POST.get('record_id')
        manager = get_object_or_404(BranchManager, id=manager_id)
        manager.user.delete()  # Deletes the associated user account
    
    except BranchManager.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Manager not found.'}, status=404)
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'success': True, 'message': 'Manager deleted successfully.'})



def get_branch_managers(request, branch_id):
    """
    Retrieves a list of managers for a specific branch as JSON data, optionally filtered by a search query.

    Purpose:
        - Provides a JSON endpoint to fetch manager details for a specific branch.

    Args:
        - branch_id (uuid): The ID of the branch to filter managers.

    Query Parameters:
        - search (str, optional): A string to filter managers by name, email, or phone.

    Returns:
        - JsonResponse: A JSON object containing a list of managers for the specified branch.
    """
    search = request.GET.get('search', None)

    managers = BranchManager.objects.filter(branches__id=branch_id).select_related('user')

    if search:
        managers = managers.filter(
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(user__email__icontains=search) |
            Q(user__phone_number__icontains=search)
        )

    data = [
        {
            'id': manager.id,
            'name': manager.user.get_full_name(),
            'email': manager.user.email,
            'phone': manager.user.phone_number,
        }
        for manager in managers
    ]
    return JsonResponse({'managers': data}, safe=False)


def manager_profile(request, manager_id):
    """
    Renders the profile page for a specific branch manager.

    Template: admin_dashboard/pages/people/manager/manager_profile.html
    Purpose:
        - Displays detailed information about a specific branch manager.

    Args:
        - manager_id (uuid): The ID of the manager to fetch.

    Returns:
        - Rendered HTML page with manager details in context.
    """
    manager = get_object_or_404(
        BranchManager.objects.select_related('user'),
        id=manager_id
    )
    return render(
        request, 
        'admin_dashboard/pages/people/manager/manager_profile.html', 
        {'manager': manager}
    )
