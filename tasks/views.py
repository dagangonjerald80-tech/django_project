"""
Views for the Task Management application.
Implements Create, Read, and Delete operations for Category and Task models.
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Category, Task
from .forms import CategoryForm, TaskForm


# =============================================================================
# Dashboard / Home
# =============================================================================

def dashboard(request):
    """
    READ - Dashboard view displaying summary statistics and recent tasks.
    Shows total categories, total tasks, and task counts by status.
    """
    categories = Category.objects.all()
    tasks = Task.objects.all()
    recent_tasks = tasks[:5]

    context = {
        'categories': categories,
        'total_categories': categories.count(),
        'total_tasks': tasks.count(),
        'pending_tasks': tasks.filter(status='PENDING').count(),
        'in_progress_tasks': tasks.filter(status='IN_PROGRESS').count(),
        'completed_tasks': tasks.filter(status='COMPLETED').count(),
        'recent_tasks': recent_tasks,
    }
    return render(request, 'tasks/dashboard.html', context)


# =============================================================================
# Category Views - Create, Read (List + Detail), Delete
# =============================================================================

def category_list(request):
    """
    READ - List all categories with their task counts.
    """
    categories = Category.objects.all()
    return render(request, 'tasks/category_list.html', {'categories': categories})


def category_detail(request, pk):
    """
    READ - Display a single category and all its associated tasks.
    """
    category = get_object_or_404(Category, pk=pk)
    tasks = category.tasks.all()
    return render(request, 'tasks/category_detail.html', {
        'category': category,
        'tasks': tasks,
    })


def category_create(request):
    """
    CREATE - Create a new category.
    GET:  Display the empty category form.
    POST: Validate and save the new category, then redirect to the category list.
    """
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.name}" created successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'tasks/category_form.html', {'form': form, 'action': 'Create'})


@require_POST
def category_delete(request, pk):
    """
    DELETE - Delete a category and all its associated tasks (CASCADE).
    Only accepts POST requests for safety.
    """
    category = get_object_or_404(Category, pk=pk)
    category_name = category.name
    category.delete()
    messages.success(request, f'Category "{category_name}" and all its tasks deleted successfully!')
    return redirect('category_list')


# =============================================================================
# Task Views - Create, Read (List + Detail), Delete
# =============================================================================

def task_list(request):
    """
    READ - List all tasks with optional filtering by status and priority.
    Supports query parameters: ?status=PENDING&priority=HIGH
    """
    tasks = Task.objects.select_related('category').all()

    # Optional filtering
    status_filter = request.GET.get('status')
    priority_filter = request.GET.get('priority')

    if status_filter:
        tasks = tasks.filter(status=status_filter)
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)

    context = {
        'tasks': tasks,
        'current_status': status_filter or '',
        'current_priority': priority_filter or '',
        'status_choices': Task.Status.choices,
        'priority_choices': Task.Priority.choices,
    }
    return render(request, 'tasks/task_list.html', context)


def task_detail(request, pk):
    """
    READ - Display full details of a single task.
    """
    task = get_object_or_404(Task.objects.select_related('category'), pk=pk)
    return render(request, 'tasks/task_detail.html', {'task': task})


def task_create(request):
    """
    CREATE - Create a new task.
    GET:  Display the empty task form.
    POST: Validate and save the new task, then redirect to the task list.
    """
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            messages.success(request, f'Task "{task.title}" created successfully!')
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Create'})


@require_POST
def task_delete(request, pk):
    """
    DELETE - Delete a single task.
    Only accepts POST requests for safety.
    """
    task = get_object_or_404(Task, pk=pk)
    task_title = task.title
    task.delete()
    messages.success(request, f'Task "{task_title}" deleted successfully!')
    return redirect('task_list')
