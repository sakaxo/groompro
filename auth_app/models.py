from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.utils.crypto import get_random_string

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, role='customer', **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')

        email = self.normalize_email(email)
        user = self.model(email=email, role=role, **extra_fields)

        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()

        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'superuser')  # Set role to superuser by default

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        if extra_fields.get('role') != 'superuser':
            raise ValueError('Superuser must have role="superuser".')

        return self.create_user(email, password, **extra_fields)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = [
        ('superuser', 'Superuser'),
        ('admin', 'Admin'),
        ('branch_manager', 'Branch Manager'),
        ('secretary', 'Secretary'),
        ('barber', 'Stylist'),
        ('customer', 'Customer'),
    ]

    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    phone_number = models.CharField(max_length=15, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)  # For admin site access
    date_joined = models.DateTimeField(auto_now_add=True)

    # Verification fields
    email_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)
    email_verification_token = models.CharField(max_length=255, blank=True)
    phone_verification_code = models.CharField(max_length=6, blank=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self):
        return self.email

    # Utility methods for role identification
    def is_superuser_role(self):
        return self.role == 'superuser'

    def is_admin(self):
        return self.role == 'admin'

    def is_branch_manager(self):
        return self.role == 'branch_manager'

    def is_secretary(self):
        return self.role == 'secretary'

    def is_barber(self):
        return self.role == 'barber'

    def is_customer(self):
        return self.role == 'customer'

    # Utility methods for full and short names
    def get_full_name(self):
        return f'{self.first_name} {self.last_name}'

    def get_short_name(self):
        return self.first_name

    # Methods for generating verification tokens
    def generate_email_verification_token(self):
        self.email_verification_token = get_random_string(50)
        self.save()

    def generate_phone_verification_code(self):
        self.phone_verification_code = get_random_string(6, allowed_chars='0123456789')
        self.save()

    # Method to check if both email and phone are verified
    def is_fully_verified(self):
        return self.email_verified and self.phone_verified

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-date_joined']
        db_table = 'auth_user'
