
from django.db import models  # Do NOT import Visitor anywhere here
import random
from django.core.mail import send_mail
from django.db import models


import environ

env = environ.Env()
environ.Env.read_env()

class Visitor(models.Model):
    resident_name = models.CharField(max_length=100)
    visitor_name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15)
    email = models.EmailField(max_length=100, null=True, blank=True)
    flat_number = models.CharField(max_length=10, null=True, blank=True)
    purpose = models.TextField()
    entry_time = models.DateTimeField(auto_now_add=True)
    otp = models.CharField(max_length=6, blank=True, null=True)  # Store OTP

    def save(self, *args, **kwargs):
        if not self.otp:  
            self.otp = str(random.randint(100000, 999999))  # Generate OTP
            self.send_otp_email()  # Send OTP email
        super().save(*args, **kwargs)

    def send_otp_email(self):
        subject = "Visitor OTP for Entry"
        message = f"Dear {self.visitor_name},\nYour OTP for entry is: {self.otp}\nFlat Number: {self.flat_number}\n\nRegards,\nSecurity Team"
        recipient_list = [self.email, env("ADMIN_EMAIL")]  

        send_mail(
            subject,
            message,
            env("EMAIL_HOST_USER"),
            recipient_list,
            fail_silently=False,
        )

    def __str__(self):
        return self.visitor_name


from django.db import models

class MaintenanceRequest(models.Model):
    resident_name = models.CharField(max_length=100)
    flat_number = models.CharField(max_length=20)
    issue_description = models.TextField()
    request_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[('Pending', 'Pending'), ('In Progress', 'In Progress'), ('Resolved', 'Resolved')],
        default='Pending'
    )

    def __str__(self):
        return f"{self.resident_name} - {self.issue_description[:20]}"
    


from django.db import models

class EmergencyAlert(models.Model):
    resident_name = models.CharField(max_length=100)
    alert_message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.resident_name}: {self.alert_message[:30]}"
    

from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    flat_number = models.CharField(max_length=10)



from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField(null=True, blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)

    def __str__(self):
        return self.title


