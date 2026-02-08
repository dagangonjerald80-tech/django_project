"""
Forms for the Task Management application.
Provides ModelForms for creating Category and Task instances.
"""

from django import forms
from .models import Category, Task


class CategoryForm(forms.ModelForm):
    """
    Form for creating a new Category.
    Fields: name, description
    """

    class Meta:
        model = Category
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category name',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter a brief description (optional)',
                'rows': 3,
            }),
        }


class TaskForm(forms.ModelForm):
    """
    Form for creating a new Task.
    Fields: title, description, priority, status, due_date, category
    """

    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'status', 'due_date', 'category']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task title',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task description (optional)',
                'rows': 3,
            }),
            'priority': forms.Select(attrs={
                'class': 'form-select',
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'category': forms.Select(attrs={
                'class': 'form-select',
            }),
        }
