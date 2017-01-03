from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from todos import views as todo_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # API URLs (from todos/urls.py)
    path('api/', include('todos.urls')),

    # Web Interface URLs
    path('', todo_views.todo_list, name='todo_list'),
    path('todo/create/', todo_views.todo_create, name='todo_create'),
    path('todo/<int:todo_id>/complete/', todo_views.complete_todo, name='complete_todo'),

    # Recurring Todos URLs
    path('recurring/', todo_views.recurring_todo_list, name='recurring_todo_list'),
    path('recurring/create/', todo_views.recurring_todo_create, name='recurring_todo_create'),
    path('recurring/<int:template_id>/toggle/', todo_views.toggle_recurring_todo, name='toggle_recurring_todo'),

    # Authentication URLs
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]