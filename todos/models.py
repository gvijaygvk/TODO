from django.db import models
from django.contrib.auth.models import User

class Todo(models.Model):
    class Priority(models.TextChoices):
        HIGH = 'High'
        MEDIUM = 'Medium'
        LOW = 'Low'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owner')
    assignees = models.ManyToManyField(User, blank=True, related_name='assigned_todos')
    shared_with = models.ManyToManyField(User, blank=True, related_name='shared_todos')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    priority = models.CharField(
        max_length=10, choices=Priority.choices, default=Priority.MEDIUM
    )
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    recurring_template = models.ForeignKey(
        'RecurringTodo', on_delete=models.SET_NULL, null=True, blank=True, related_name='instances'
    )

    def __str__(self):
        return self.title


class RecurringTodo(models.Model):
    class Recurrence(models.TextChoices):
        DAILY = 'DAILY', 'Daily'
        WEEKLY = 'WEEKLY', 'Weekly'
        MONTHLY = 'MONTHLY', 'Monthly'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recurring_owner')
    assignees = models.ManyToManyField(User, blank=True, related_name='recurring_assigned_todos')

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=10, choices=Todo.Priority.choices, default=Todo.Priority.MEDIUM)

    recurrence_pattern = models.CharField(max_length=10, choices=Recurrence.choices)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True, help_text="Leave blank for tasks that repeat indefinitely.")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} ({self.get_recurrence_pattern_display()})"

class ActivityLog(models.Model):
    todo = models.ForeignKey(Todo, on_delete=models.CASCADE, related_name='logs')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=64)
    timestamp = models.DateTimeField(auto_now_add=True)
    message = models.TextField(blank=True)