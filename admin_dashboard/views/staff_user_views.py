from admin_dashboard.validation.staff_users import validate_user_data
from django.contrib.auth import get_user_model
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import  require_POST
from django.db.models import Q



User = get_user_model()

def staff_users(request):
    return render(request, 'admin_dashboard/pages/staff_users.html')


def get_users(request):
    """ Get a list of users """
    search_query = request.GET.get("search", None)
  
    users = User.objects.filter(user_type='staff')

    if search_query:
        users = users.filter(
            Q(email__icontains=search_query) |
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(phone_number__icontains=search_query) |
            Q(gender=search_query) 
        )


    users = [
        {
        "id": user.id, 
         "email": user.email, 
         "first_name": user.first_name, 
         "last_name": user.last_name, 
         "phone_number": user.phone_number,
         "gender": user.gender,
         "status": user.is_active,
        }
        for user in users
    ]
    return JsonResponse({"users": users}, status=200)



@require_POST
def create_update_user(request):
    """ Create or update a user """
    errors = {}

    user_id = request.POST.get("user_id", None)  # Retrieve user_id for updates

    validated_data, errors = validate_user_data(request.POST, user_id)


    if errors:
            return JsonResponse({"errors": errors, "success": False, "message":"Validation error"})

    try:
        if user_id:
            # Update existing user
            user = get_object_or_404(User, pk=user_id)
            
            user.email = validated_data['email']
            user.first_name = validated_data['first_name']
            user.last_name = validated_data['last_name']
            user.phone_number =validated_data['phone_number'] 
            user.gender = validated_data['gender']
            user.save()
            return JsonResponse({"message": "User updated successfully.", "success": True})
        
        else:
            
            User.objects.create_user(
                **validated_data,
                user_type='staff'
            )
            return JsonResponse({"message": "User created successfully.",  "success": True})

    except Exception as e:
        return JsonResponse({"message": f"An error occurred: {str(e)}", "success": False}, status=500)


@require_POST
def delete_user(request):
    """ Delete a user """
    try:
        user_id = request.POST.get("record_id")
        user = get_object_or_404(User, pk=user_id)
        user.delete()

        return JsonResponse({"message": "User deleted successfully.", "success": True})
    
    except User.DoesNotExist:
        return JsonResponse({"message": "User not found.", "success": False}, status=404)
    
    except Exception as e:
        return JsonResponse({"message": f"An error occurred: {str(e)}", "success": False}, status=500)