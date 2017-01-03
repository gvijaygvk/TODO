from django.contrib import admin
from .models import Todo, ActivityLog, RecurringTodo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'priority', 'completed', 'due_date')
    list_filter = ('completed', 'priority', 'user')
    search_fields = ('title', 'description', 'user__username')
    # Use filter_horizontal for a better UI for ManyToManyFields
    filter_horizontal = ('assignees', 'shared_with',)
    readonly_fields = ('created_at',)
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'completed')
        }),
        ('Organization', {
            'fields': ('user', 'assignees', 'shared_with')
        }),
        ('Details', {
            'fields': ('priority', 'due_date', 'created_at')
        }),
    )

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('todo', 'user', 'action', 'timestamp')
    list_filter = ('action', 'user')
    search_fields = ('todo__title', 'user__username', 'message')
    readonly_fields = ('timestamp',)

@admin.register(RecurringTodo)
class RecurringTodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'recurrence_pattern', 'start_date', 'end_date', 'is_active')
    list_filter = ('is_active', 'recurrence_pattern', 'user')
    search_fields = ('title', 'description', 'user__username')
    filter_horizontal = ('assignees',)