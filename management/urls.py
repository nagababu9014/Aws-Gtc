from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import (
    add_visitor, visitor_list, submit_request, view_requests, request_submitted,
    resident_dashboard, admin_dashboard, submit_emergency_alert, view_emergency_alerts,
    user_login, user_register, user_logout, admin_choice, trigger_emergency_alert, view_events, add_event
)
from django.conf import settings
from django.conf.urls.static import static
from django.urls import reverse_lazy

urlpatterns = [
    path('add-visitor/', add_visitor, name='add_visitor'),
    path('security/visitor-list/', visitor_list, name='visitor_list'),
    path('submit-request/', submit_request, name='submit_request'),
    path('view-requests/', view_requests, name='view_requests'),
    path('request-submitted/', request_submitted, name='request_submitted'),
    path("admin-dashboard/", admin_dashboard, name="admin_dashboard"),
    
    path('submit-emergency-alert/', submit_emergency_alert, name='submit_emergency_alert'),
    path('view-emergency-alerts/', view_emergency_alerts, name='view_emergency_alerts'),

    path("register/", user_register, name="register"),
    path("login/", user_login, name="login"),
    path("logout/", user_logout, name="logout"),
    
    path("resident-dashboard/", resident_dashboard, name="resident_dashboard"),
    path("admin-choice/", admin_choice, name="admin_choice"),
    
    path('events/', view_events, name='view_events'),
    path('add-event/', add_event, name='add_event'),

    path("send-alert/", trigger_emergency_alert, name="trigger_emergency_alert"),

    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='auth_login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='auth_login'), name='auth_logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

LOGIN_REDIRECT_URL = reverse_lazy("resident_dashboard")
