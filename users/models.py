from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # Additional fields for Beacon users (replacing generic profile)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_officer = models.BooleanField(default=False, help_text="Designates whether this user is an admin officer.")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    
    # Campus info (optional for now, but good for scaling)
    campus = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.username
