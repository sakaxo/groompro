from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import  require_POST
from login_required import login_not_required
from django.http import JsonResponse
from django.shortcuts import render
from core_app.models import Branch
from django.db.models import Q


def branches(request):
    """ Render the branches page. """
    return render(request, 'admin_dashboard/pages/branch/branches.html')


def manage_branch(request, slug):
    branch = get_object_or_404(Branch, slug=slug)

    context = {
        'branch': branch,
    }
    return render(request, 'admin_dashboard/pages/branch/manage_branch.html' , context)


def branch_list(request):
    """
        Retrieve and return a list of branches as a JSON response. Optionally filter branches by a search query.
        
        JsonResponse: A JSON response containing a list of branches. Each branch is represented as a dictionary with keys:
            - id (uuid): The branch ID.
            - name (str): The branch name.
            - location (str): The branch location.
            - phone (str): The branch phone number.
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
    Handles creating or updating a branch based on POST data.

    Expects the following POST parameters:
        - branch_id (optional): ID of the branch to update. If not provided, a new branch is created.
        - name: Name of the branch.
        - location: Location of the branch.
        - phone: Phone number of the branch.
        
        JsonResponse: A JSON response with the operation result.
        Exception: Returns a 500 status code with the error message if an error occurs.
    """

    branch_id = request.POST.get('branch_id')
    name = request.POST.get('name')
    location = request.POST.get('location')
    phone = request.POST.get('phone')
    email = request.POST.get('email')

    # Validate data
    if not name or not location or not phone or not email:
        return JsonResponse({'success': False, 'message': 'All fields are required'}, status=400)

    try:
        # Create the branch
        if branch_id:
            branch = get_object_or_404(Branch, id=branch_id)
            branch.name = name
            branch.location = location
            branch.phone = phone
            branch.email = email
            branch.save()

            message = 'Branch updated successfully'

        else:

            Branch.objects.create(name=name, location=location, phone=phone, email=email)
        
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
