from django.db import models
from django.contrib.auth.models import User

class Donor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    age = models.IntegerField()
    blood_group = models.CharField(max_length=5)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        if self.user:
            return self.user.username
        else:
            return f"Donor {self.id}"  # fallback


class BloodStock(models.Model):
    blood_group = models.CharField(max_length=5)
    units = models.IntegerField()

    def __str__(self):
        return self.blood_group


class BloodRequest(models.Model):
    patient_name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5)
    units = models.IntegerField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return self.patient_name
