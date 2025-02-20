from django.contrib import admin
from .models import Visitor  # Ensure correct import

@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = ('resident_name', 'visitor_name', 'contact_number', 'purpose', 'entry_time')  # Use correct fields
    search_fields = ('resident_name', 'visitor_name', 'contact_number')
    list_filter = ('entry_time',)
from .models import MaintenanceRequest

@admin.register(MaintenanceRequest)
class MaintenanceRequestAdmin(admin.ModelAdmin):
    list_display = ('resident_name', 'flat_number', 'issue_description', 'request_date', 'status')
    list_filter = ('status', 'request_date')
    search_fields = ('resident_name', 'flat_number', 'issue_description')


from django.contrib import admin
from .models import EmergencyAlert

from django.contrib import admin
from .models import EmergencyAlert

class EmergencyAlertAdmin(admin.ModelAdmin):
    list_display = ('resident_name', 'alert_message', 'timestamp')  # Fields must match the model
    search_fields = ('resident_name', 'alert_message')
    list_filter = ('timestamp',)

admin.site.register(EmergencyAlert, EmergencyAlertAdmin)



from django.contrib import admin
from .models import UserProfile  # Import UserProfile model

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "full_name", "email", "phone_number", "flat_number")  # Display these columns
    search_fields = ("user__username", "full_name", "email", "phone_number", "flat_number")  # Search functionality



from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'time')
