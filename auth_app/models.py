
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils.crypto import get_random_string
from .managers import CustomUserManager
from django.db import models
import uuid
from django.templatetags.static import static

# Custom User Model
class CustomUser(AbstractBaseUser, PermissionsMixin):
    # Broad categories for users
    user_type = models.CharField(
        max_length=20,
        choices=[
            ('superadmin', 'Super Admin'),  # Top-level system users
            ('staff', 'Staff'),  # Branch-level employees
            ('stylist', 'Stylist'),  # Salon stylists
            ('branch_manager', 'Branch Manager'),  # Branch managers
            ('customer', 'Customer'),  # Salon customers
        ],
        default='customer',  
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    phone_number = models.CharField(max_length=15, unique=True)
    gender = models.CharField(max_length=10, default='', blank=True)

    date_of_birth = models.DateField(null=True, blank=True)

    profile_pic = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    
    is_active = models.BooleanField(default=True)  # Indicates if the account is active
    date_joined = models.DateTimeField(auto_now_add=True)

    # Verification fields
    email_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)
    email_verification_token = models.CharField(max_length=255, blank=True)
    phone_verification_code = models.CharField(max_length=6, blank=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'phone_number']

    def __str__(self):
        return f"{self.email} ({self.get_user_type_display()})"

    # Utility methods for user types
    def is_superadmin(self):
        return self.user_type == 'superadmin'

    def is_staff_member(self):
        return self.user_type == 'staff'

    def is_stylist(self):
        return self.user_type == 'stylist'
    
    def is_branch_manager(self):
        return self.user_type == 'branch_manager'

    def is_customer(self):
        return self.user_type == 'customer'

    # Name utilities
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def get_short_name(self):
        return self.first_name

    # Verification token utilities
    def generate_email_verification_token(self):
        self.email_verification_token = get_random_string(50)
        self.save()

    def generate_phone_verification_code(self):
        self.phone_verification_code = get_random_string(6, allowed_chars='0123456789')
        self.save()

    def is_fully_verified(self):
        return self.email_verified and self.phone_verified
    

    def get_profile_pic_url(self):
        """
        Returns the URL of the user's profile picture. If no profile picture is available, 
        it falls back to a static default avatar image.
        """
        if self.profile_pic:
            return self.profile_pic.url
        # return static("assets/images/users/user-dummy-img.jpg")
        return f"https://ui-avatars.com/api/?name={self.get_full_name()}&background=random"
    

    # delete profile pic when user is deleted
    def delete(self, *args, **kwargs):
        if self.profile_pic:
            self.profile_pic.delete()
        super().delete(*args, **kwargs)

    
    def save(self, *args, **kwargs):
        # Capitalize first and last names, and convert email to lowercase
        self.first_name = self.first_name.title()
        self.last_name = self.last_name.title()
        self.email = self.email.lower()
        super(CustomUser, self).save(*args, **kwargs)

        


    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-date_joined']
        db_table = 'auth_user'
