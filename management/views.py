from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Visitor,BookedVehicle,Celebration
from .forms import VisitorForm,BookedVehicleForm,CelebrationForm
from django.shortcuts import render, redirect
from .models import UserProfile
import random
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import VisitorForm
import environ


env = environ.Env()
environ.Env.read_env()

def generate_otp():
    return str(random.randint(100000, 999999))  # 6-digit OTP

@login_required
def add_visitor(request):
    if request.method == 'POST':
        form = VisitorForm(request.POST)
        if form.is_valid():
            visitor = form.save(commit=False)  # Save but don't commit yet
            otp = generate_otp()  # Generate OTP
            visitor.otp = otp

            user_profile = UserProfile.objects.get(user=request.user)
            visitor.flat_number = user_profile.flat_number

            visitor.save()

            # Send OTP to visitor and admin
            subject = "Visitor OTP for Entry"
            message = f"Dear {visitor.visitor_name},\nYour OTP for entry is: {otp}\n\nRegards,\nSecurity Team"
            
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,  # Use settings instead of env() here
                [visitor.email, settings.ADMIN_EMAIL],  # Use settings instead of env()
                fail_silently=False,
            )

            return redirect('resident_dashboard')  # Redirect after submission

    else:
        form = VisitorForm()

    return render(request, 'add_visitor.html', {'form': form})


# Function to check if the user is a staff member
def is_security(user):
    return user.is_staff  # Only staff (admin/security) can access visitor list

@login_required
@user_passes_test(is_security)
def visitor_list(request):
    visitors = Visitor.objects.all().order_by('-entry_time')
    return render(request, 'visitor_list.html', {'visitors': visitors})


from django.contrib.auth.decorators import login_required, user_passes_test
from .models import MaintenanceRequest
from .forms import MaintenanceRequestForm

# Check if user is admin
def is_admin(user):
    return user.is_authenticated and user.is_staff

# Resident View - Submit Maintenance Request
from django.shortcuts import render, redirect
from .forms import MaintenanceRequestForm

def submit_request(request):
    if request.method == 'POST':
        form = MaintenanceRequestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('resident_dashboard')  # Redirects to confirmation page
    else:
        form = MaintenanceRequestForm()
    return render(request, 'submit_request.html', {'form': form})

def request_submitted(request):
    return render(request, 'request_submitted.html')  # New confirmation page




# Admin View - View All Requests (Restricted to Admins)
@login_required
@user_passes_test(is_admin)
def view_requests(request):
    requests = MaintenanceRequest.objects.all()
    return render(request, 'view_requests.html', {'requests': requests})


from django.shortcuts import render

from django.contrib.auth.decorators import login_required

@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:  # Allow only superusers
        return redirect("login")  # Redirect non-superusers to login page

    return render(request, "admin_dashboard.html")


from django.shortcuts import render

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

# @login_required
# def resident_dashboard(request):
#     if request.user.groups.filter(name="Residents").exists():
#         return render(request, "resident_dashboard.html")
#     else:
#         return redirect("login")




from django.shortcuts import render, redirect
from .models import EmergencyAlert
from .forms import EmergencyAlertForm

def submit_emergency_alert(request):
    if request.method == "POST":
        form = EmergencyAlertForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('resident_dashboard')
    else:
        form = EmergencyAlertForm()
    return render(request, 'submit_emergency_alert.html', {'form': form})

def view_emergency_alerts(request):
    alerts = EmergencyAlert.objects.all().order_by('-timestamp')
    return render(request, 'view_emergency_alerts.html', {'alerts': alerts})


from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

from django.contrib.auth.models import User, Group
from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import UserProfile  # Import UserProfile model

def user_register(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()
        full_name = request.POST.get("full_name", "").strip()
        email = request.POST.get("email", "").strip()
        phone_number = request.POST.get("phone_number", "").strip()
        flat_number = request.POST.get("flat_number", "").strip()

        # Validate required fields
        if not username or not password or not email:
            messages.error(request, "Username, Password, and a valid Email are required.")
            return redirect("register")

        # Check if username or email already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Please log in.")
            return redirect("login")
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered. Please use a different email.")
            return redirect("register")

        try:
            # Create user
            user = User.objects.create(
                username=username, 
                email=email, 
                password=make_password(password)
            )

            # Create user profile
            UserProfile.objects.create(
                user=user, 
                full_name=full_name or "N/A",  # Default value if empty
                email=email,  # Pass email explicitly to avoid empty entry
                phone_number=phone_number or "N/A", 
                flat_number=flat_number or "N/A"
            )

            # Add user to "Residents" group
            group, created = Group.objects.get_or_create(name="Residents")
            user.groups.add(group)

            messages.success(request, "Registration successful. Please log in.")
            return redirect("login")

        except Exception as e:
            messages.error(request, f"An error occurred: {e}")
            return redirect("register")

    return render(request, "register.html")

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User, Group
from django.shortcuts import render, redirect
from django.contrib import messages

# Function to check if a user is a superuser
def is_superuser(user):
    return user.is_superuser

# Login View (Redirects Superuser to Admin Choice Page)
def user_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_superuser:
                return redirect("admin_choice")  # Redirect superusers to admin choice page
            elif user.groups.filter(name="Residents").exists():
                return redirect("resident_dashboard")
            return redirect("login")

        messages.error(request, "Invalid username or password.")
        return redirect("login")

    return render(request, "login.html")

# Admin Choice View (Only Superuser Can Access)
@login_required
@user_passes_test(is_superuser)  # Restrict access to only superusers
def admin_choice(request):
    return render(request, "admin_choice.html")

# Logout View
def user_logout(request):
    logout(request)
    return redirect("login")


def resident_dashboard(request):
    if not request.user.is_authenticated:  # Check if user is logged in
        return redirect("login")  # Redirect to login page

    if request.user.groups.filter(name="Residents").exists():  # Check user group
        events = Event.objects.order_by('date')
        return render(request, 'resident_dashboard.html', {'events': events,'name':request.user.username})    
    return redirect("login")  # Redirect if not in the correct group

from django.shortcuts import redirect
from .utils import send_emergency_alert

def trigger_emergency_alert(request):
    send_emergency_alert("Emergency Alert!", "There is an emergency. Please take action immediately.")
    return redirect("admin_dashboard")  # Redirect to admin page after sending alert

from django.shortcuts import render
from .models import Event

def view_events(request):
    events = Event.objects.all()
    return render(request, 'events.html', {'events': events})


from django.shortcuts import render, redirect
from .models import Event
from .forms import EventForm

from django.shortcuts import render, redirect
from .forms import EventForm

from django.shortcuts import render, redirect
from .forms import EventForm

def add_event(request):
    if request.method == "POST":
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')  # Redirect after successful submission
    else:
        form = EventForm()

    return render(request, 'add_event.html', {'form': form})

def homepage(request):
    return render(request,"index.html")

# ---------------- Book Vehicle Entry ----------------
def book_vehicle_entry(request):
    if request.method == "POST":
        form = BookedVehicleForm(request.POST)
        if form.is_valid():
            booked_vehicle = form.save(commit=False)
            booked_vehicle.resident = request.user
            booked_vehicle.save()
            messages.success(request, "Your vehicle information has been submitted to security.")
            return redirect('resident_dashboard')
    else:
        form = BookedVehicleForm()
    return render(request, 'book_vehicle_entry.html', {'form': form})

def view_vehicle_entries(request):
    vehicle_entries = BookedVehicle.objects.all().order_by('-submitted_at')
    return render(request, 'view_booked_vehicles.html', {'vehicle_entries': vehicle_entries})

# ---------------- Celebrations ----------------
def add_celebration(request):
    if request.method == "POST":
        form = CelebrationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Celebration shared successfully!")
            return redirect('resident_dashboard')
    else:
        form = CelebrationForm()
    return render(request, 'add_celebration.html', {'form': form})

@login_required
def view_celebrations(request):
    celebrations = Celebration.objects.all().order_by('-event_date')
    return render(request, 'view_celebrations.html', {'celebrations': celebrations})




