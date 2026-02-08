"""
DRF API Views for the Task Management application.

Uses ModelViewSet to provide full CRUD operations:
  - CREATE  : POST   /api/categories/   or  /api/tasks/
  - READ    : GET    /api/categories/   or  /api/tasks/       (List)
              GET    /api/categories/1/  or  /api/tasks/1/     (Detail)
  - UPDATE  : PUT    /api/categories/1/  or  /api/tasks/1/     (Full update)
              PATCH  /api/categories/1/  or  /api/tasks/1/     (Partial update)
  - DELETE  : DELETE /api/categories/1/  or  /api/tasks/1/
"""

from rest_framework import viewsets, status
from rest_framework.response import Response
from django.db.models import Count

from .models import Category, Task
from .serializers import CategorySerializer, TaskSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    """
    API ViewSet for Category model.

    Provides the following actions:
      - list()     -> GET /api/categories/          (Read all categories)
      - create()   -> POST /api/categories/         (Create a new category)
      - retrieve() -> GET /api/categories/{id}/     (Read a single category)
      - update()   -> PUT /api/categories/{id}/     (Update entire category)
      - partial_update() -> PATCH /api/categories/{id}/ (Update specific fields)
      - destroy()  -> DELETE /api/categories/{id}/  (Delete a category)
    """
    serializer_class = CategorySerializer

    def get_queryset(self):
        """
        Return all categories annotated with their task count.
        The annotation adds a 'task_count' field to each category.
        """
        return Category.objects.annotate(task_count=Count('tasks')).order_by('name')

    def create(self, request, *args, **kwargs):
        """
        CREATE - Create a new category.

        Expected JSON body:
        {
            "name": "Work",
            "description": "Work-related tasks"
        }
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        """
        UPDATE - Update an existing category (full update with PUT).

        Expected JSON body:
        {
            "name": "Updated Name",
            "description": "Updated description"
        }
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):
        """
        UPDATE (Partial) - Update specific fields of a category (PATCH).

        Expected JSON body (only include fields to update):
        {
            "description": "New description only"
        }
        """
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        """
        DELETE - Delete a category and all its associated tasks (CASCADE).
        Returns 204 No Content on success.
        """
        instance = self.get_object()
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class TaskViewSet(viewsets.ModelViewSet):
    """
    API ViewSet for Task model.

    Provides the following actions:
      - list()     -> GET /api/tasks/          (Read all tasks)
      - create()   -> POST /api/tasks/         (Create a new task)
      - retrieve() -> GET /api/tasks/{id}/     (Read a single task)
      - update()   -> PUT /api/tasks/{id}/     (Update entire task)
      - partial_update() -> PATCH /api/tasks/{id}/ (Update specific fields)
      - destroy()  -> DELETE /api/tasks/{id}/  (Delete a task)

    Query Parameters for filtering:
      - ?status=PENDING          (filter by status)
      - ?priority=HIGH           (filter by priority)
      - ?category=1              (filter by category ID)
    """
    serializer_class = TaskSerializer

    def get_queryset(self):
        """
        Return tasks with optional filtering by status, priority, and category.
        Uses select_related for efficient category lookups.
        """
        queryset = Task.objects.select_related('category').all()

        # Filter by status (e.g., ?status=PENDING)
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)

        # Filter by priority (e.g., ?priority=HIGH)
        priority_filter = self.request.query_params.get('priority')
        if priority_filter:
            queryset = queryset.filter(priority=priority_filter)

        # Filter by category (e.g., ?category=1)
        category_filter = self.request.query_params.get('category')
        if category_filter:
            queryset = queryset.filter(category_id=category_filter)

        return queryset

    def create(self, request, *args, **kwargs):
        """
        CREATE - Create a new task.

        Expected JSON body:
        {
            "title": "Complete assignment",
            "description": "Finish the Django REST Framework assignment",
            "priority": "HIGH",
            "status": "PENDING",
            "due_date": "2026-03-01",
            "category": 1
        }
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        """
        UPDATE - Update an existing task (full update with PUT).

        Expected JSON body (all fields required for PUT):
        {
            "title": "Updated title",
            "description": "Updated description",
            "priority": "LOW",
            "status": "COMPLETED",
            "due_date": "2026-03-15",
            "category": 1
        }
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):
        """
        UPDATE (Partial) - Update specific fields of a task (PATCH).

        Expected JSON body (only include fields to update):
        {
            "status": "COMPLETED"
        }
        """
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        """
        DELETE - Delete a task.
        Returns 204 No Content on success.
        """
        instance = self.get_object()
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
