from django import forms
from .models import Visitor

class VisitorForm(forms.ModelForm):
    class Meta:
        model = Visitor
        fields = ['visitor_name', 'contact_number', 'entry_time', 'email']
        # removed 'otp' field here



from .models import MaintenanceRequest

class MaintenanceRequestForm(forms.ModelForm):
    class Meta:
        model = MaintenanceRequest
        fields = ['resident_name', 'flat_number', 'issue_description']



from django import forms
from .models import EmergencyAlert

class EmergencyAlertForm(forms.ModelForm):
    class Meta:
        model = EmergencyAlert
        fields = ['resident_name', 'alert_message']


from django.contrib.auth.models import User
from django import forms
from .models import UserProfile
class UserRegistrationForm(forms.ModelForm):
    full_name = forms.CharField(max_length=100)
    email = forms.EmailField()
    phone_number = forms.CharField(max_length=15)
    flat_number = forms.CharField(max_length=10)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]  # Add this line
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
            UserProfile.objects.create(
                user=user,
                full_name=self.cleaned_data["full_name"],
                email=self.cleaned_data["email"],
                phone_number=self.cleaned_data["phone_number"],
                flat_number=self.cleaned_data["flat_number"]
        )
        return user

from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date', 'time', 'description', 'image']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }

from .models import BookedVehicle,Celebration
# Booked Vehicle Form
class BookedVehicleForm(forms.ModelForm):
    class Meta:
        model = BookedVehicle
        fields = ['flat_number', 'driver_name', 'vehicle_number', 'vehicle_type', 'arrival_time']

# Celebration Form
class CelebrationForm(forms.ModelForm):
    class Meta:
        model = Celebration
        fields = ['resident_name', 'flat_number', 'event_type', 'event_date', 'message', 'image']
