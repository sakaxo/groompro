# from django.db import models
# from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager, Group
# import uuid

# # Custom User Manager
# class CustomUserManager(BaseUserManager):
#     def create_user(self, email, password=None, **extra_fields):
#         if not email:
#             raise ValueError('The Email field must be set')
#         email = self.normalize_email(email)
#         user = self.model(email=email, **extra_fields)
#         user.set_password(password)
#         user.save(using=self._db)
#         return user

#     def create_superuser(self, email, password=None, **extra_fields):
#         extra_fields.setdefault('is_staff', True)
#         extra_fields.setdefault('is_superuser', True)
#         return self.create_user(email, password, **extra_fields)


# # Custom User Model
# class User(AbstractBaseUser, PermissionsMixin):
#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
#     email = models.EmailField(unique=True)
#     first_name = models.CharField(max_length=30, blank=True)
#     last_name = models.CharField(max_length=30, blank=True)
#     phone_number = models.CharField(max_length=15, blank=True, null=True)

#     # Broad categories for users
#     user_type = models.CharField(
#         max_length=20,
#         choices=[
#             ('superadmin', 'Superadmin'),  # Top-level system users
#             ('staff', 'Staff'),  # Branch-level employees
#             ('stylist', 'Stylist'),  # Salon stylists
#             ('customer', 'Customer'),  # Salon customers
#         ],
#         default='customer',  # Default user type
#     )
#     is_active = models.BooleanField(default=True)
#     is_staff = models.BooleanField(default=False)

#     objects = CustomUserManager()

#     USERNAME_FIELD = 'email'
#     REQUIRED_FIELDS = []

#     def __str__(self):
#         return f"{self.email} ({self.get_user_type_display()})"

#     def get_full_name(self):
#         return f"{self.first_name} {self.last_name}".strip()

#     def get_short_name(self):
#         return self.first_name

#     def is_superadmin(self):
#         return self.user_type == 'superadmin'

#     def is_staff_member(self):
#         return self.user_type == 'staff'

#     def is_customer(self):
#         return self.user_type == 'customer'


# # Branch Model
# class Branch(models.Model):
#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
#     name = models.CharField(max_length=100)
#     location = models.CharField(max_length=255)
#     phone = models.CharField(max_length=15)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.name

#     class Meta:
#         verbose_name = "Branch"
#         verbose_name_plural = "Branches"
#         db_table = "branch"
#         ordering = ['-created_at']


# class BranchSettings(models.Model):
#     branch = models.OneToOneField(Branch, on_delete=models.CASCADE, related_name="settings")
#     operating_hours = models.JSONField(default=dict)  # Example: {"Monday": "9:00-18:00", "Tuesday": "Closed"}
#     blackout_dates = models.JSONField(default=list)  # Example: ["2024-12-25", "2024-01-01"]

#     def __str__(self):
#         return f"Settings for {self.branch.name}"

#     class Meta:
#         verbose_name = "Branch Settings"
#         verbose_name_plural = "Branch Settings"
#         db_table = "branch_settings"


# # Service Model
# class Service(models.Model):
#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
#     name = models.CharField(max_length=100)
#     description = models.TextField(blank=True)
#     duration = models.IntegerField()  # Duration in minutes
#     base_price = models.DecimalField(max_digits=10, decimal_places=2)  # Default price
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return self.name

#     class Meta:
#         verbose_name = "Service"
#         verbose_name_plural = "Services"
#         db_table = "service"
#         ordering = ['-created_at', '-updated_at']


# class BranchService(models.Model):
#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
#     service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="branch_services")
#     branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="services")
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     active = models.BooleanField(default=True)

#     def __str__(self):
#         return f"{self.service.name} at {self.branch.name}"

#     class Meta:
#         verbose_name = "Branch Service"
#         verbose_name_plural = "Branch Services"
#         db_table = "branch_service"


# # Profile Models
# class BranchManagerProfile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="branch_manager_profile")
#     branch = models.OneToOneField(Branch, on_delete=models.SET_NULL, null=True, blank=True, related_name="manager_profile")
#     experience_years = models.PositiveIntegerField(null=True, blank=True)
#     certifications = models.TextField(blank=True)

#     def __str__(self):
#         return f"{self.user.get_full_name()} - Manager at {self.branch.name if self.branch else 'No Branch'}"

#     class Meta:
#         verbose_name = "Branch Manager Profile"
#         verbose_name_plural = "Branch Manager Profiles"


# class BarberProfile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="barber_profile")
#     experience_level = models.CharField(max_length=50, choices=[('junior', 'Junior'), ('senior', 'Senior'), ('master', 'Master')])
#     specialities = models.TextField(blank=True)
#     hire_date = models.DateField(null=True, blank=True)
#     available = models.BooleanField(default=True)

#     def __str__(self):
#         return f"{self.user.get_full_name()} - {self.experience_level.capitalize()} Barber"

#     class Meta:
#         verbose_name = "Barber Profile"
#         verbose_name_plural = "Barber Profiles"


# class CustomerProfile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="customer_profile")
#     address = models.CharField(max_length=255, blank=True)
#     loyalty_points = models.PositiveIntegerField(default=0)
#     preferred_stylist = models.ForeignKey(
#         BarberProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='preferred_customers'
#     )

#     def __str__(self):
#         return f"{self.user.get_full_name()} - Customer"

#     class Meta:
#         verbose_name = "Customer Profile"
#         verbose_name_plural = "Customer Profiles"
