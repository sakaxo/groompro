from django.shortcuts import render, get_object_or_404, redirect
from core_app.models import Service, BranchService, Branch
from django.http import JsonResponse
from django.views.decorators.http import  require_POST
from django.db.models import Q


def manage_services(request):
    return render(request, 'admin_dashboard/pages/service/services.html')


# from django.shortcuts import render, get_object_or_404, redirect
# from .forms import ServiceForm, BranchServiceForm
# from django.http import HttpResponse

# Service Views

def service_list(request):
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
            'created_at': service.created_at.strftime('%d-%m-%Y'),
            'updated_at': service.updated_at.strftime('%d-%m-%Y')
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
def delete_service(request):
    service_id = request.POST.get('record_id')

    try:
        service = get_object_or_404(Service, id=service_id)
        service.delete()

    except Service.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Service does not exist'}, status=404)
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)


    return JsonResponse({'success': True, 'message': 'Service deleted successfully'})


# def branch_service_list(request):
#     branch_id = request.GET.get('branch_id')
#     search_query = request.GET.get('search', '')

#     branch = get_object_or_404(Branch, id=branch_id)

#     services = branch.services.all()

#     services = Service.objects.all()

#     if search_query:
#         services = services.filter(
#             Q(name__icontains=search_query) |
#             Q(duration__icontains=search_query) |
#             Q(base_price__icontains=search_query)

#         )

#     services_list = [
#         {
#             'id': service.id,
#             'name': service.name,
#             'description': service.description,
#             'duration': service.duration,
#             'base_price': service.base_price,
#             'created_at': service.created_at.strftime('%d-%m-%Y'),
#             'updated_at': service.updated_at.strftime('%d-%m-%Y')
#         }

#         for service in services
#     ]
#     return JsonResponse({'services': services_list})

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


# def branchservice_delete(request, pk):
#     branch_service = get_object_or_404(BranchService, pk=pk)
#     if request.method == "POST":
#         branch_service.delete()
#         return redirect('branchservice_list')
#     return render(request, 'branchservice_confirm_delete.html', {'branch_service': branch_service})
