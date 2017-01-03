from django.core.management.base import BaseCommand
from django.utils import timezone
from dateutil.relativedelta import relativedelta
from todos.models import RecurringTodo, Todo

class Command(BaseCommand):
    help = 'Generates Todo instances from active RecurringTodo templates for all missed periods up to today.'

    def handle(self, *args, **options):
        today = timezone.now().date()
        # Get all active templates that should have started by today
        active_templates = RecurringTodo.objects.filter(
            is_active=True,
            start_date__lte=today
        )

        self.stdout.write(f"Found {active_templates.count()} active recurring templates to process...")

        for template in active_templates:
            # Deactivate the template if its end date has passed
            if template.end_date and today > template.end_date:
                template.is_active = False
                template.save()
                self.stdout.write(self.style.WARNING(f"Deactivated template '{template.title}' as its end date has passed."))
                continue

            # Determine the date to start generating from.
            last_instance = template.instances.order_by('-due_date').first()
            start_from = last_instance.due_date if last_instance else template.start_date - relativedelta(days=1)

            # Determine the time delta for the next occurrence
            if template.recurrence_pattern == RecurringTodo.Recurrence.DAILY:
                delta = relativedelta(days=1)
            elif template.recurrence_pattern == RecurringTodo.Recurrence.WEEKLY:
                delta = relativedelta(weeks=1)
            else:  # MONTHLY
                delta = relativedelta(months=1)

            next_due_date = start_from + delta

            # Generate all missing todos from the last one up to today
            while next_due_date <= today:
                # Stop if we are past the end date
                if template.end_date and next_due_date > template.end_date:
                    break

                # Create the new Todo instance, or get it if it somehow already exists
                new_todo, created = Todo.objects.get_or_create(
                    recurring_template=template,
                    due_date=next_due_date,
                    defaults={
                        'user': template.user,
                        'title': template.title,
                        'description': template.description,
                        'priority': template.priority,
                    }
                )
                if created:
                    new_todo.assignees.set(template.assignees.all())
                    self.stdout.write(self.style.SUCCESS(f"  -> Generated todo '{template.title}' for {next_due_date}"))
                
                next_due_date += delta

        self.stdout.write(self.style.SUCCESS('Finished generating recurring todos.'))