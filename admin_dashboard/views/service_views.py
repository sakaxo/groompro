from django.shortcuts import render, get_object_or_404, redirect
from core_app.models import Service, BranchService, Branch
from django.http import JsonResponse
from django.views.decorators.http import  require_POST
from django.db.models import Q
from django.views.decorators.csrf import csrf_exempt
import json



def manage_services(request):
    return render(request, 'admin_dashboard/pages/service/services.html')



def service_list(request):
    """
        Retrieve and return a list of services as a JSON response. Optionally filter services by a search query.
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
    service_id = request.POST.get('service_id')
    name = request.POST.get('name')
    description = request.POST.get('description')
    duration = request.POST.get('duration')
    base_price = request.POST.get('base_price')

    try:
        if service_id:
            service = get_object_or_404(Service, id=service_id)
            service.name = name
            service.description = description
            service.duration = duration
            service.base_price = base_price
            service.save()

            message = 'Service updated successfully'

        else:
            service = Service.objects.create(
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
        Handles the retrieval and filtering of service objects that are not assigned to a branch.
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
    # branch_id = request.GET.get('branch_id')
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
            # 'description': branch_service.service.description,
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
        Delete a branch service instance.
    """
    if request.method == "POST":
        service_id = request.POST.get('record_id')
        branch_service = get_object_or_404(BranchService, id=service_id)

        result = branch_service.delete()
        
        if not result:
            return JsonResponse({'success': False, 'message': 'An error occurred while deleting the branch service'}, status=500)
    
    return JsonResponse({'success': True, 'message': 'Branch service deleted successfully'})
    



# # BranchService Views

# def branchservice_list(request):
#     branch_services = BranchService.objects.select_related('service', 'branch').all()
#     return render(request, 'branchservice_list.html', {'branch_services': branch_services})


# def branchservice_detail(request, pk):
#     branch_service = get_object_or_404(BranchService, pk=pk)
#     return render(request, 'branchservice_detail.html', {'branch_service': branch_service})


# def branchservice_create(request):
#     if request.method == "POST":
#         form = BranchServiceForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('branchservice_list')
#     else:
#         form = BranchServiceForm()
#     return render(request, 'branchservice_form.html', {'form': form})


# def branchservice_update(request, pk):
#     branch_service = get_object_or_404(BranchService, pk=pk)
#     if request.method == "POST":
#         form = BranchServiceForm(request.POST, instance=branch_service)
#         if form.is_valid():
#             form.save()
#             return redirect('branchservice_detail', pk=pk)
#     else:
#         form = BranchServiceForm(instance=branch_service)
#     return render(request, 'branchservice_form.html', {'form': form})


