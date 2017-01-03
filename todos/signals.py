from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Todo
from django.utils import timezone
from .utils import send_due_notification

@receiver(post_save, sender=Todo)
def todo_due_notification(sender, instance, **kwargs):
    if instance.due_date and instance.due_date == timezone.now().date():
        emails = [instance.user.email] + [user.email for user in instance.shared_with.all()]
        send_due_notification(instance, emails)