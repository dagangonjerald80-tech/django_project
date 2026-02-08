"""
DRF Serializers for the Task Management application.

Serializers convert Django model instances to/from JSON.
These are used by the API views to handle request/response data.
"""

from rest_framework import serializers
from .models import Category, Task


class CategorySerializer(serializers.ModelSerializer):
    """
    Serializer for the Category model.

    - Handles Create, Read, Update, and Delete operations.
    - 'task_count' is a read-only field that returns the number of tasks
      associated with the category.
    - 'created_at' is read-only (auto-set by the model).
    """
    task_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'task_count', 'created_at']
        read_only_fields = ['id', 'created_at']


class TaskSerializer(serializers.ModelSerializer):
    """
    Serializer for the Task model.

    - Handles Create, Read, Update, and Delete operations.
    - 'category_name' is a read-only field displaying the related category's name.
    - 'category' is a PrimaryKeyRelatedField used when creating/updating a task
      (you send the category's ID).
    - 'created_at' and 'updated_at' are read-only (auto-set by the model).
    """
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'priority',
            'status',
            'due_date',
            'category',
            'category_name',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
