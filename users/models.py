from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        LANDLORD = "LANDLORD", "Landlord"
        TENANT = "TENANT", "Tenant"

    role = models.CharField(max_length=50, choices=Role.choices, default=Role.TENANT)
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = self.Role.ADMIN
        super().save(*args, **kwargs)

    @property
    def is_landlord(self):
        return self.role == self.Role.LANDLORD
    
    @property
    def is_tenant(self):
        return self.role == self.Role.TENANT

    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN or self.is_superuser

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username}"
