from django.contrib.auth import get_user_model
from django.db import models
import uuid


User = get_user_model()

class Branch(models.Model):
    """
    Branch model representing a branch for the barbershop.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=100, unique=True, blank=False, null=False, editable=False)

    name = models.CharField(max_length=100, unique=True)
    location = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True, null=True)
    image = models.ImageField(upload_to='branch_images/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.name
    
    def get_image_url(self):
        # return the image url if image is available, else return a placeholder image
        if self.image:
            return self.image.url
        
        return "https://via.placeholder.com/150"
        

    class Meta:
        verbose_name = "Branch"
        verbose_name_plural = "Branches"
        db_table = "branch"
        ordering = ['-created_at', '-updated_at']


class Service(models.Model):
    """
    Service model representing a base service the barbershop offers.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=100, unique=True, blank=False, null=True, editable=False)
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    duration = models.IntegerField(default=30)  # Duration in minutes, default 30 minutes
    base_price = models.DecimalField(max_digits=10, decimal_places=2)  # Default price

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.name
    

    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"
        db_table = "service"
        # use both created_at and updated_at fields for ordering
        ordering = ['-created_at', '-updated_at'] # descending order

        

class BranchService(models.Model):
    """ Branch Service model representing a service offered at a specific branch """
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="branch_services")
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="services")
    price = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.service.name} at {self.branch.name}"

    class Meta:
        verbose_name = "Branch Service"
        verbose_name_plural = "Branch Services"
        db_table = "branch_service"
        ordering = ['-created_at', '-updated_at'] # descending order






class CustomerProfile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="customer_profile")
    address = models.CharField(max_length=255, blank=True)
    loyalty_points = models.IntegerField(default=0)
    preferred_stylist = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'role': 'barber'}, related_name='preferred_customers')

    def __str__(self):
        return f"Customer Profile: {self.user.get_full_name()}"

    class Meta:
        verbose_name = "Customer Profile"
        verbose_name_plural = "Customer Profiles"



# Appointment Booking Models
from django.db import models
from django.utils.timezone import now
from datetime import datetime, timedelta

# class Appointment(models.Model):
#     STATUS_CHOICES = [
#         ('pending', 'Pending'),
#         ('confirmed', 'Confirmed'),
#         ('completed', 'Completed'),
#         ('cancelled', 'Cancelled'),
#     ]

#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
#     customer = models.ForeignKey(
#         'CustomerProfile', 
#         on_delete=models.SET_NULL, 
#         null=True, 
#         blank=True, 
#         related_name="appointments"
#     )
#     guest_name = models.CharField(max_length=100, blank=True)
#     guest_email = models.EmailField(blank=True)
#     guest_phone = models.CharField(max_length=15, blank=True)
#     stylist = models.ForeignKey('StylistProfile', on_delete=models.SET_NULL, null=True, blank=True)
#     branch = models.ForeignKey('Branch', on_delete=models.SET_NULL, null=True, blank=True)
#     service = models.CharField(max_length=100)
#     date = models.DateField()
#     time = models.TimeField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
#     notes = models.TextField(blank=True)

#     def clean(self):
#         if not self.customer and not (self.guest_name and self.guest_email and self.guest_phone):
#             raise ValidationError("Either a registered customer or guest details must be provided.")
#         if self.date < now().date() or (self.date == now().date() and self.time < now().time()):
#             raise ValidationError("Appointments cannot be scheduled in the past.")

#     def is_future_appointment(self):
#         appointment_datetime = datetime.combine(self.date, self.time)
#         return appointment_datetime > now()

#     def get_customer_display(self):
#         if self.customer:
#             return self.customer.get_full_name()
#         return f"{self.guest_name} (Guest)"

#     def get_contact_info(self):
#         if self.customer:
#             return {"email": self.customer.user.email, "phone": self.customer.user.phone_number}
#         return {"email": self.guest_email, "phone": self.guest_phone}

#     def get_status_label(self):
#         status_labels = {
#             'pending': 'Pending Confirmation',
#             'confirmed': 'Confirmed',
#             'completed': 'Completed',
#             'cancelled': 'Cancelled',
#         }
#         return status_labels.get(self.status, 'Unknown')

#     def confirm(self):
#         self.status = 'confirmed'
#         self.save(update_fields=['status'])

#     def cancel(self):
#         self.status = 'cancelled'
#         self.save(update_fields=['status'])

#     def complete(self):
#         self.status = 'completed'
#         self.save(update_fields=['status'])

#     @classmethod
#     def for_customer(cls, customer):
#         return cls.objects.filter(customer=customer)

#     @classmethod
#     def upcoming_appointments(cls):
#         return cls.objects.filter(
#             date__gt=now().date() | (models.Q(date=now().date()) & models.Q(time__gte=now().time()))
#         )

# Payroll Management Models
class Payroll(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # barber = models.ForeignKey('BarberProfile', on_delete=models.CASCADE, related_name='payrolls')
    total_earnings = models.DecimalField(max_digits=10, decimal_places=2)
    period_start = models.DateField()
    period_end = models.DateField()
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payroll for {self.barber.user.get_full_name()} from {self.period_start} to {self.period_end}"

    class Meta:
        verbose_name = "Payroll"
        verbose_name_plural = "Payrolls"
        db_table = "payroll"

# Leave Management Models
class LeaveRequest(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # barber = models.ForeignKey('BarberProfile', on_delete=models.CASCADE, related_name='leave_requests')
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=[('pending', 'Pending'), ('approved', 'Approved'), ('denied', 'Denied')], default='pending')
    requested_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Leave request by {self.barber.user.get_full_name()} from {self.start_date} to {self.end_date}"

    class Meta:
        verbose_name = "Leave Request"
        verbose_name_plural = "Leave Requests"
        db_table = "leave_request"


# Reviews and Ratings Models
class Review(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    customer = models.ForeignKey('CustomerProfile', on_delete=models.CASCADE, related_name='reviews')
    # barber = models.ForeignKey('BarberProfile', on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])  # 1 to 5 stars
    comments = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.customer.user.get_full_name()} for {self.barber.user.get_full_name()} - {self.rating} stars"

    class Meta:
        verbose_name = "Review"
        verbose_name_plural = "Reviews"
        db_table = "review"


# Payment Records Models
# class Payment(models.Model):
#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
#     appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='payment')
#     amount = models.DecimalField(max_digits=10, decimal_places=2)
#     payment_method = models.CharField(max_length=20, choices=[('online', 'Online'), ('cash', 'Cash')], default='cash')
#     payment_status = models.CharField(max_length=20, choices=[('pending', 'Pending'), ('paid', 'Paid')], default='pending')
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Payment of {self.amount} for {self.appointment}"

#     class Meta:
#         verbose_name = "Payment"
#         verbose_name_plural = "Payments"
#         db_table = "payment"