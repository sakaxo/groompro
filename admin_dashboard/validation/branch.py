from core_app.models import Branch
from django.contrib.auth import get_user_model

User = get_user_model()

def validate_branch_data(data, branch=None):
    """
    Validate the input data for creating or updating a branch.
    """
    errors = {}

    # Extract fields
    name = data.get('name')
    location = data.get('location')
    phone = data.get('phone')
    email = data.get('email')

    # Validation checks
    if not name:
        errors['name'] = 'Branch name is required'
    elif Branch.objects.filter(name=name).exclude(id=branch.id if branch else None).exists():
        errors['name'] = 'Branch name already exists'

    if not email:
        errors['email'] = 'Branch email is required'
    elif Branch.objects.filter(email=email).exclude(id=branch.id if branch else None).exists():
        errors['email'] = 'Branch email already exists'

    if not location:
        errors['location'] = 'Branch location is required'

    if not phone:
        errors['phone'] = 'Branch phone number is required'

    return errors, name, location, phone, email



def validate_manager_data(data):
    errors = {}

    if not data.get('first_name'):
        errors['first_name'] = "First name is required."
    if not data.get('last_name'):
        errors['last_name'] = "Last name is required."
    if not data.get('email'):
        errors['email'] = "Email is required."
    elif User.objects.filter(email=data['email']).exists():
        errors['email'] = "Email already exists."
    if not data.get('phone_number'):
        errors['phone_number'] = "Phone number is required."
    elif User.objects.filter(phone_number=data['phone_number']).exists():
        errors['phone_number'] = "Phone number already exists."

    return (not bool(errors), errors)
