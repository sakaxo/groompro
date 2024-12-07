from core_app.models import Service


def validate_service_data(data, service=None):
    """
    Validate the input data for creating or updating a service.
    """
    errors = {}

    # Extract fields
    name = data.get('name')
    description = data.get('description')
    duration = data.get('duration')
    base_price = data.get('base_price')

    # Validation checks
    if not name:
        errors['name'] = 'Service name is required'
    elif Service.objects.filter(name=name).exclude(id=service.id if service else None).exists():
        errors['name'] = 'Service name already exists'

    if not duration:
        errors['duration'] = 'Service duration is required'
    else:
        try:
            duration = int(duration)
            if duration <= 0:
                errors['duration'] = 'Duration must be a positive integer'
        except ValueError:
            errors['duration'] = 'Duration must be an integer'

    if not base_price:
        errors['base_price'] = 'Service base price is required'
    else:
        try:
            base_price = float(base_price)
            if base_price <= 0:
                errors['base_price'] = 'Base price must be a positive number'
        except ValueError:
            errors['base_price'] = 'Base price must be a number'

    return errors, name, description, duration, base_price



def validate_branch_service_data(data):
    """
    Validates the input data for editing a branch service.

    Args:
        data (dict): A dictionary containing the POST data.

    Returns:
        errors (dict): A dictionary of validation errors.
        branch_price (float): The validated and converted branch price.
    """
    errors = {}
    branch_price = data.get('branch_price')

    # Validate branch price
    if not branch_price:
        errors['branch_price'] = 'Branch price is required'
    else:
        try:
            branch_price = float(branch_price)
        except ValueError:
            errors['branch_price'] = 'Branch price must be a number'

    return errors, branch_price
