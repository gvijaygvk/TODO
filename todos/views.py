from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Todo, RecurringTodo
from .serializers import TodoSerializer, UserSerializer


# --- Template-based Views ---

@login_required
def todo_list(request):
    """
    Displays the list of todos owned by or assigned to the current user.
    """
    # For GET requests:
    current_user = request.user
    todos = Todo.objects.filter(
        Q(user=current_user) | Q(assignees=current_user)
    ).distinct().order_by('completed', '-created_at')
    
    context = {
        'todos': todos,
    }
    return render(request, 'todos/todo_list.html', context)


@login_required
def todo_create(request):
    """
    Handles the creation of a new todo item.
    - GET: Displays the creation form.
    - POST: Processes the form submission.
    """
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        due_date = request.POST.get('due_date') or None
        priority = request.POST.get('priority', 'Medium')
        assignee_ids = request.POST.getlist('assignees')

        if title:
            todo = Todo.objects.create(
                user=request.user,
                title=title,
                description=description,
                due_date=due_date,
                priority=priority
            )
            if assignee_ids:
                assignees = User.objects.filter(id__in=assignee_ids)
                todo.assignees.set(assignees)
            else:
                # Self-assign if no one else is assigned
                todo.assignees.add(request.user)
        return redirect('todo_list')
    
    # For GET requests, prepare context for the form
    all_users = User.objects.all().order_by('username')
    context = {
        'all_users': all_users,
    }
    return render(request, 'todos/todo_create.html', context)


@login_required
def complete_todo(request, todo_id):
    """
    Toggles the 'completed' status of a Todo item.
    """
    todo = get_object_or_404(Todo, id=todo_id)
    
    # Ensure the user is the owner or an assignee before changing status
    if request.user == todo.user or request.user in todo.assignees.all():
        todo.completed = not todo.completed
        todo.save()
        
    return redirect('todo_list')


@login_required
def recurring_todo_list(request):
    """
    Displays the list of recurring todo templates owned by the current user.
    """
    templates = RecurringTodo.objects.filter(user=request.user).order_by('-is_active', 'start_date')
    context = {
        'templates': templates,
    }
    return render(request, 'todos/recurring_todo_list.html', context)


@login_required
def recurring_todo_create(request):
    """
    Handles the creation of a new recurring todo template.
    """
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        priority = request.POST.get('priority', 'Medium')
        assignee_ids = request.POST.getlist('assignees')
        recurrence_pattern = request.POST.get('recurrence_pattern')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date') or None

        if title and recurrence_pattern and start_date:
            template = RecurringTodo.objects.create(
                user=request.user,
                title=title,
                description=description,
                priority=priority,
                recurrence_pattern=recurrence_pattern,
                start_date=start_date,
                end_date=end_date,
            )
            if assignee_ids:
                assignees = User.objects.filter(id__in=assignee_ids)
                template.assignees.set(assignees)

            return redirect('recurring_todo_list')

    # For GET requests
    all_users = User.objects.all().order_by('username')
    context = {
        'all_users': all_users,
        'recurrence_choices': RecurringTodo.Recurrence.choices,
    }
    return render(request, 'todos/recurring_todo_create.html', context)


@login_required
def toggle_recurring_todo(request, template_id):
    """
    Toggles the 'is_active' status of a RecurringTodo template.
    """
    template = get_object_or_404(RecurringTodo, id=template_id, user=request.user)
    template.is_active = not template.is_active
    template.save()
    return redirect('recurring_todo_list')


# --- API Views (existing code) ---

class TodoViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows todos to be viewed or edited.
    """

# --- API Views (existing code) ---

class TodoViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows todos to be viewed or edited.
    """
    queryset = Todo.objects.all().order_by('-created_at')
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Todo.objects.filter(Q(user=user) | Q(assignees=user)).distinct()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)