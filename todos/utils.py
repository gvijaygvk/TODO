from django.core.mail import send_mail

def send_due_notification(todo, emails):
    subject = f"Todo Due: {todo.title}"
    message = f"Your todo '{todo.title}' is due on {todo.due_date}."
    send_mail(subject, message, None, emails)