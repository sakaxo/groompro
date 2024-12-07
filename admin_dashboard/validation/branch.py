from core_app.models import Branch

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