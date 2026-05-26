from django.db import models
from backend.models import doctors

# Create your models here.
class contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    subject=models.CharField(max_length=200)
    message=models.TextField()

    def __str__(self):
        return self.name
class Appointment(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    doctor=models.ForeignKey(doctors, on_delete=models.CASCADE)
    date=models.DateTimeField()
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.doctor.name}"