"""
File: service_views.py
Description:
    This file contains views for managing "Service" and "BranchService" entities in the admin dashboard. 
    The views enable the following functionalities:
    - Rendering templates for service-related pages.
    - Listing and filtering services and branch-specific services.
    - Creating, updating, and deleting services at both global and branch levels.
    - Managing service associations with branches.
    - Supporting JSON-based API endpoints for service operations.

"""

from admin_dashboard.validation.service import validate_service_data, validate_branch_service_data
from core_app.models import Service, BranchService, Branch
from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import  require_POST
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.db.models import Q
import json


def services(request):
    """
    Renders the page for managing global services.

    Template: admin_dashboard/pages/service/services.html
    Purpose:
        - Displays the global services management page where administrators can view, add, edit, or delete services.

    Returns:
        - Rendered HTML page for managing services.
    """
    return render(request, 'admin_dashboard/pages/service/services.html')


def service_list(request):
    """
    Retrieves a list of global services as JSON data, optionally filtered by a search query.

    Query Parameters:
        - search (str, optional): A string to filter services by name, duration, or base price.

    Returns:
        - JsonResponse: A JSON object containing a list of services with their details.
    """
    search_query = request.GET.get('search', '')

    services = Service.objects.all()

    if search_query:
        services = services.filter(
            Q(name__icontains=search_query) |
            Q(duration__icontains=search_query) |
            Q(base_price__icontains=search_query)

        )

    services_list = [
        {
            'id': service.id,
            'name': service.name,
            'description': service.description,
            'duration': service.duration,
            'base_price': service.base_price,
            'created_at': service.created_at.strftime('%b %d, %Y'),
            'updated_at': service.updated_at.strftime('%b %d, %Y')
        }

        for service in services
    ]
    return JsonResponse({'services': services_list})



@require_POST
def create_update_service(request):
    """
    Creates or updates a global service based on POST data.

    POST Parameters:
        - service_id (int, optional): ID of the service to update (for updates only).
        - name (str): Name of the service (required).
        - description (str): Description of the service (optional).
        - duration (uuid): Duration of the service (required).
        - base_price (float): Base price of the service (required).

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
            - errors (dict, optional): Validation errors, if any.
    """

    service_id = request.POST.get('service_id')
    service = None

    if service_id:
        service = get_object_or_404(Service, id=service_id)

    # Validate the input data
    errors, name, description, duration, base_price = validate_service_data(request.POST, service)

    if errors:
        return JsonResponse({'success': False, 'errors': errors, 'message': 'Validation errors occurred'})

    try:
        # Update existing service
        if service:
            service.name = name
            service.description = description
            service.duration = duration
            service.base_price = base_price
            service.save()
            message = 'Service updated successfully'
        else:
            # Create new service
            Service.objects.create(
                name=name,
                description=description,
                duration=duration,
                base_price=base_price
            )
            message = 'Service created successfully'

        return JsonResponse({'success': True, 'message': message})

    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)


@require_POST
def delete_base_service(request):
    """
    Deletes a global service based on the provided service ID.

    POST Parameters:
        - record_id (uuid): ID of the service to delete.

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
    """

    service_id = request.POST.get('record_id')

    try:
        service = get_object_or_404(Service, id=service_id)
        service.delete()

    except Service.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Service does not exist'}, status=404)
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)


    return JsonResponse({'success': True, 'message': 'Service deleted successfully'})



def get_unassociated_services_for_branch(request, branch_id):
    """
    Retrieves a list of services that are not associated with a specific branch.

    Args:
        branch_id (uuid): ID of the branch to filter unassociated services.

    Query Parameters:
        - search (str, optional): A string to filter unassociated services by name, duration, or base price.

    Returns:
        - JsonResponse: A JSON object containing unassociated services with their details.
    """

    search_query = request.GET.get('search', '')

    branch = get_object_or_404(Branch, id=branch_id)

    services = Service.objects.exclude(branch_services__branch=branch).filter(is_active=True)

    if search_query:
        services = services.filter(
            Q(name__icontains=search_query) |
            Q(duration__icontains=search_query) |
            Q(base_price__icontains=search_query)

        )

    services_list = [
        {
            'id': service.id,
            'name': service.name,
            'description': service.description,
            'duration': service.duration,
            'base_price': service.base_price,
            'created_at': service.created_at.strftime('%b %d, %Y'),
            'updated_at': service.updated_at.strftime('%b %d, %Y')
        }

        for service in services
    ]
    return JsonResponse({'services': services_list})


def get_branch_services(request, branch_id):
    """
    Retrieves a list of services associated with a specific branch.

    Args:
        branch_id (uuid): ID of the branch to filter services.

    Query Parameters:
        - search (str, optional): A string to filter associated services by name, duration, or price.

    Returns:
        - JsonResponse: A JSON object containing branch-specific services and their details.
    """
    search_query = request.GET.get('search', '')

    branch = get_object_or_404(Branch, id=branch_id)

    branch_services = branch.services.all()

    if search_query:
        branch_services = branch_services.filter(
            Q(service__name__icontains=search_query) |
            Q(service__duration__icontains=search_query) |
            Q(service__base_price__icontains=search_query) |
            Q(price__icontains=search_query)

        )

    services_list = [
        {
            'id': branch_service.id,
            'name': branch_service.service.name,
            'duration': branch_service.service.duration,
            'base_price': branch_service.service.base_price,
            'branch_price': branch_service.price,
            'status': branch_service.is_active
           
        }

        for branch_service in branch_services
    ]
    return JsonResponse({'services': services_list})


@csrf_exempt
@require_POST
def add_branch_services(request):
    """
    Adds services to a specific branch, creating or updating branch-service associations.

    Purpose:
        - Associates global services with a branch and optionally sets a custom branch-specific price.

    POST Parameters:
        - branch_id (uuid): ID of the branch to which services are being added (required).
        - services (list of dicts): A JSON-encoded list of service objects with the following keys:
            - id (uuid): ID of the global service being associated (required).
            - branch_price (float, optional): Custom price for the service at the branch level.

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Summary of the operation.
    """

    try:
        branch_id = request.POST.get("branch_id")  
        services = request.POST.get("services")  # Get services as a JSON string

        if not branch_id:
            return JsonResponse({"success": False, "message": "Branch ID is required."}, status=400)

        # Parse the services JSON string into a Python list
        services = json.loads(services) if services else []

        # Fetch the branch instance
        branch = get_object_or_404(Branch, id=branch_id)

        # Process each service
        count = 0
        for service_data in services:
            service_id = service_data.get("id")
            branch_price = service_data.get("branch_price")

            # Fetch the global service instance
            service = get_object_or_404(Service, id=service_id)

            # Create or update the BranchService entry
            BranchService.objects.update_or_create(
                branch=branch,
                service=service,
                defaults={
                    "price": branch_price or service.base_price,  # Use the branch price or fallback to base price
                    "is_active": True,  # Automatically activate the service
                },
            )
            count += 1

        return JsonResponse({"success": True, "message": f"{count} services added successfully."})

    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=400)


@csrf_exempt
@require_POST
def remove_branch_services(request):
    """
    Removes associations between services and a branch.

    Purpose:
        - Deletes branch-service associations based on the provided service IDs.

    POST Parameters:
        - branch_id (uuid): ID of the branch from which services are being removed (required).
        - services (list of int): A JSON-encoded list of IDs representing branch-service records to delete.

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Summary of the operation.
    """

    try:
        branch_id = request.POST.get("branch_id")  
        branch_services = request.POST.get("services")  # Get services as a JSON string

        if not branch_id:
            return JsonResponse({"success": False, "message": "Branch ID is required."}, status=400)

        # Parse the services JSON string into a Python list
        branch_services = json.loads(branch_services) if branch_services else []

        if not branch_services:
            return JsonResponse({"success": False, "message": "No services selected for removal."}, status=400)

        # Fetch the branch instance
        branch = get_object_or_404(Branch, id=branch_id)

        # Process each service ID
        deleted_count = 0   
        for branch_service_id in branch_services:
            # Fetch and delete the branch service instance
            deleted_result = BranchService.objects.get(branch=branch, id=branch_service_id).delete()
            deleted_count += deleted_result[0]  # result[0] gives the number of rows deleted

        message = f"{deleted_count} services removed successfully." if deleted_count else "No services removed."

        return JsonResponse({"success": True, "message": message})

    except Exception as e:
        return JsonResponse({"success": False, "message":f"An unexpected error occured:  {str(e)}"}, status=400)


@require_POST
def delete_branch_service(request):
    """
    Deletes a single branch-service association.

    Purpose:
        - Removes the association between a service and a branch by deleting the branch-service record.

    POST Parameters:
        - record_id (uuid): ID of the branch-service record to delete (required).

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
    """
    
    if request.method == "POST":
        service_id = request.POST.get('record_id')
        branch_service = get_object_or_404(BranchService, id=service_id)

        result = branch_service.delete()
        
        if not result:
            return JsonResponse({'success': False, 'message': 'An error occurred while deleting the branch service'}, status=500)
    
    return JsonResponse({'success': True, 'message': 'Branch service deleted successfully'})
    

@require_POST
def edit_branch_service(request, branch_id):
    """
    Edits a branch service by updating its price.

    Args:
        branch_id (uuid): ID of the branch to which the service belongs.

    POST Parameters:
        - branch_price (float): The new price for the branch service (required).
        - service_id (uuid): The ID of the service being updated (required).

    Returns:
        - JsonResponse:
            - success (bool): Whether the operation succeeded.
            - message (str): Success or error message.
            - errors (dict, optional): Validation errors, if any.
    """
    branch = get_object_or_404(Branch, pk=branch_id)
    service_id = request.POST.get('service_id') 
    status = request.POST.get('status') == "on" # convert the status to boolean

    # Validate the input data
    errors, branch_price = validate_branch_service_data(request.POST)

    if errors:
        return JsonResponse({'success': False, 'errors': errors, 'message': 'Validation errors occurred'})

    try:
        # # Fetch the BranchService instance
        branch_service = get_object_or_404(BranchService, branch=branch, id=service_id)

        # # Update and save the branch service
        branch_service.price = branch_price
        branch_service.is_active = status
        branch_service.save()

        return JsonResponse({'success': True, 'message': 'Branch service updated successfully'})

    except BranchService.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Branch service does not exist'}, status=404)

    except Exception as e:
        return JsonResponse({'success': False, 'message': f"An error occurred: {str(e)}"}, status=500)