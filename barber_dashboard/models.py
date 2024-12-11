from django.db import models
import uuid
from django.contrib.auth import get_user_model
from django.templatetags.static import static

User = get_user_model()


class StylistProfile(models.Model):
    EXPERIENCE_LEVEL_CHOICES = [
        ('junior', 'Junior'),
        ('senior', 'Senior'),
        ('master', 'Master'),
    ]

    STATUS_CHOICES = [
        ('active', 'Active'),
        ('on_leave', 'On Leave'),
        ('retired', 'Retired'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="stylist_profile"
    )
    branch = models.ForeignKey(
        'core_app.Branch',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="stylists",
        help_text="The branch where the stylist works."
    )
    profile_bg = models.ImageField(upload_to='profile_backgrounds/', null=True, blank=True)
    
    experience_level = models.CharField(
        max_length=50,
        choices=EXPERIENCE_LEVEL_CHOICES
    )
    specialities = models.TextField(
        blank=True,
        help_text="Comma-separated list of specialties."
    )
    available = models.BooleanField(
        default=True,
        help_text="Indicates if the stylist is available for appointments."
    )
    hire_date = models.DateField(
        null=True,
        blank=True
    )
    address = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional address of the stylist."
    )
    bio = models.TextField(
        blank=True,
        help_text="Short description or biography of the stylist."
    )

    # Social Media Handles
    instagram_handle = models.CharField(
        max_length=100,
        blank=True,
        help_text="Instagram handle of the stylist."
    )
    twitter_handle = models.CharField(
        max_length=100,
        blank=True,
        help_text="Twitter handle of the stylist."
    )
    tiktok_handle = models.CharField(
        max_length=100,
        blank=True,
        help_text="TikTok handle of the stylist."
    )

    # Work Schedule
    work_days = models.CharField(
        max_length=100,
        blank=True,
        help_text="Days the stylist is available, e.g., 'Mon, Tue, Wed'."
    )
    shift_hours = models.CharField(
        max_length=50,
        blank=True,
        help_text="Hours of work, e.g., '09:00-17:00'."
    )

    # Performance Metrics
    ratings = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=0.0,
        help_text="Average customer rating (out of 5)."
    )
    completed_appointments = models.PositiveIntegerField(
        default=0,
        help_text="Total number of completed appointments."
    )

    # Financials
    hourly_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Hourly pay rate for the stylist."
    )
    commission_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Commission rate for services provided."
    )

    # Service Specializations
    services = models.ManyToManyField(
        'core_app.Service',
        blank=True,
        related_name="specialist_stylists",
        help_text="List of services the stylist specializes in."
    )

    # Additional Information
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active'
    )
    achievements = models.TextField(
        blank=True,
        help_text="Awards, certifications, or notable achievements."
    )
    priority = models.PositiveIntegerField(
        default=0,
        help_text="Priority order for display (lower is higher priority)."
    )

    def __str__(self):
        return f"Stylist Profile: {self.user.get_full_name()}"

    # Useful methods
    def is_available(self):
        return self.available and self.status == 'active'

    def specializes_in(self, service_id):
        return self.services.filter(id=service_id).exists()

    def update_ratings(self, new_rating):
        total_reviews = self.completed_appointments
        current_average = self.ratings
        updated_average = ((current_average * total_reviews) + new_rating) / (total_reviews + 1)
        self.ratings = round(updated_average, 2)
        self.completed_appointments += 1
        self.save()

    def get_social_media_links(self):
        links = {}
        if self.instagram_handle:
            links['Instagram'] = f"https://instagram.com/{self.instagram_handle}"
            
        if self.twitter_handle:
            links['Twitter'] = f"https://twitter.com/{self.twitter_handle}"

        if self.tiktok_handle:
            links['TikTok'] = f"https://tiktok.com/@{self.tiktok_handle}"
        return links

    def calculate_earnings(self, hours_worked=None, total_services_cost=None):
        if hours_worked and self.hourly_rate:
            return round(hours_worked * self.hourly_rate, 2)
        elif total_services_cost and self.commission_rate:
            return round(total_services_cost * (self.commission_rate / 100), 2)
        return 0.0

    def get_specialties(self):
        return [specialty.strip() for specialty in self.specialities.split(',') if specialty.strip()]

    def get_priority_rank(self):
        return self.priority or 1000

    def get_formatted_schedule(self):
        days = self.work_days if self.work_days else "Not Set"
        hours = self.shift_hours if self.shift_hours else "Not Set"
        return f"Days: {days}, Hours: {hours}"

    def get_achievements(self):
        return [achievement.strip() for achievement in self.achievements.split('\n') if achievement.strip()]

    def get_full_name(self):
        return self.user.get_full_name()
    
    def get_profile_bg_url(self):
        """
        Returns the URL of the stylist's profile bg picture. If no profile bg picture is available, 
        it falls back to a static default image.
        """
        if self.profile_bg:
            return self.profile_bg.url
        return static("assets/images/stylist-profile-bg.jpeg")
    
     # delete profile bg when stylist is deleted
    def delete(self, *args, **kwargs):
        if self.profile_bg:
            self.profile_bg.delete()
        super().delete(*args, **kwargs)

    class Meta:
        verbose_name = "Stylist Profile"
        verbose_name_plural = "Stylist Profiles"
        db_table = "stylist_profile"
        ordering = ['-user__date_joined']
