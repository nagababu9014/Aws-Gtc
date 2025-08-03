import logging
from django.core.mail import send_mail
from django.contrib.auth.models import User

logger = logging.getLogger(__name__)

def send_emergency_alert(subject, message):
    users = User.objects.exclude(email="")  
    recipient_list = list(users.values_list("email", flat=True))

    if recipient_list:
        try:
            send_mail(
                subject,
                message,
                "postmaster@sandbox98fdad67f391474cbfd89e9b5deee1d1.mailgun.org",
                recipient_list,
                fail_silently=False,
            )
            logger.info(f"Emergency alert sent to {len(recipient_list)} users.")
        except Exception as e:
            logger.error(f"Error sending emergency alert: {e}")
    else:
        logger.warning("No users with email found. Emergency alert not sent.")
