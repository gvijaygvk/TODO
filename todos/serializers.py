from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Todo, ActivityLog

class UserSerializer(serializers.ModelSerializer):
    """Serializer for the User model, exposing basic info."""
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name']

class TodoSerializer(serializers.ModelSerializer):
    """Serializer for the Todo model."""
    # Use UserSerializer for read operations to show user details
    assignees = UserSerializer(many=True, read_only=True)
    # Use PrimaryKeyRelatedField for write operations to accept a list of user IDs
    assignees_ids = serializers.PrimaryKeyRelatedField(
        many=True, queryset=User.objects.all(), source='assignees', write_only=True, required=False
    )
    user = UserSerializer(read_only=True) # The owner

    class Meta:
        model = Todo
        fields = [
            'id', 'title', 'description', 'completed', 'priority',
            'due_date', 'created_at', 'user', 'assignees', 'assignees_ids'
        ]
        read_only_fields = ['user', 'created_at']

    def create(self, validated_data):
        # The owner is set in the view's perform_create method
        return super().create(validated_data)

class ActivityLogSerializer(serializers.ModelSerializer):
    """Serializer for the ActivityLog model."""
    user = UserSerializer(read_only=True)

    class Meta:
        model = ActivityLog
        fields = ['id', 'user', 'action', 'timestamp', 'message']