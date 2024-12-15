from django.contrib.auth import get_user_model
import re

User = get_user_model()


EMAIL_REGEX = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
PHONE_REGEX = r'^\+?1?\d{9,15}$'
WEBSITE_REGEX = r'^(https?:\/\/|www\.)[^\s/$.?#].[^\s]*$'



def validate_user_data(data, user_id=None):
    """
    Validates the data for creating or updating a company user.

    Parameters:
        - data: dictionary (e.g., request.POST)
        - user_id: optional; ID of the user being updated (None for creation)
    Returns:
        - validated_data: dictionary of validated fields
        - errors: dictionary of validation errors
    """
    errors = {}
    validated_data = {}

    # Validate First Name
    first_name = data.get('first_name')
    if not first_name:
        errors['first_name'] = 'First name is required.'
    else:
        validated_data['first_name'] = first_name

    # Validate Last Name
    last_name = data.get('last_name')
    if not last_name:
        errors['last_name'] = 'Last name is required.'
    else:
        validated_data['last_name'] = last_name

    # Validate Phone Number
    phone_number = data.get('phone_number')
    if not phone_number:
        errors['phone_number'] = 'Phone number is required.'

    elif not re.match(PHONE_REGEX, phone_number):
        errors['phone_number'] = 'Phone number is invalid'
    else:
        validated_data['phone_number'] = phone_number

    # Validate Email
    email = data.get('email')
    if not email:
        errors['email'] = 'Email is required.'
    elif not re.match(EMAIL_REGEX, email):
        errors['email'] = 'Email is invalid.'
    else:
        validated_data['email'] = email

    # Validate Gender
    gender = data.get('gender')
    if not gender:
        errors['gender'] = 'Gender is required.'
    else:
        validated_data['gender'] = gender


    # Ensuring Email and Phone Number Uniqueness
    if user_id:  # For updates, exclude the current user
        if User.objects.filter(email=email).exclude(id=user_id).exists():
            errors['email'] = 'Email already exists.'
        if User.objects.filter(phone_number=phone_number).exclude(id=user_id).exists():
            errors['phone_number'] = 'Phone number already exists.'
            
    else:  # For creation, ensure email and phone number are unique
        if User.objects.filter(email=email).exists():
            errors['email'] = 'Email already exists.'
        if User.objects.filter(phone_number=phone_number).exists():
            errors['phone_number'] = 'Phone number already exists.'

    return validated_data, errors