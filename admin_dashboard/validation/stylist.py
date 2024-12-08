
from django.contrib.auth import get_user_model
User = get_user_model()

def validate_stylist_data(data):
    """
    Validate the stylist data from the request.

    Args:
        data (dict): Dictionary containing the input data to validate.

    Returns:
        tuple: A boolean indicating validity and a dictionary of errors.
    """
    errors = {}

    first_name = data.get('first_name')
    last_name = data.get('last_name')
    email = data.get('email')
    phone_number = data.get('phone_number')
    experience_level = data.get('experience_level')

    if not first_name:
        errors['first_name'] = 'First name is required.'
    if not last_name:
        errors['last_name'] = 'Last name is required.'
    if not email:
        errors['email'] = 'Email is required.'
    elif User.objects.filter(email=email).exists():
        errors['email'] = 'Email already exists.'
    if not phone_number:
        errors['phone_number'] = 'Phone number is required.'
    elif User.objects.filter(phone_number=phone_number).exists():
        errors['phone_number'] = 'Phone number already exists.'
    if not experience_level:
        errors['experience_level'] = 'Experience level is required.'

    return len(errors) == 0, errors
