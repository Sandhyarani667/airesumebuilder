from django.db import models
from django.contrib.auth.models import User


class Resume(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    address = models.TextField(blank=True)

    education = models.TextField()

    experience = models.TextField()

    skills = models.TextField()

    projects = models.TextField(blank=True)

    summary = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    role = models.CharField(max_length=100, blank=True, null=True)

    certifications = models.TextField(blank=True, null=True)

    achievements = models.TextField(blank=True, null=True)

    
    def __str__(self):
        return self.full_name