"""
Models for the Task Management application.

ERD (Entity Relationship Diagram):
===================================

+------------------+         +------------------------+
|    Category      |         |         Task           |
+------------------+         +------------------------+
| PK  id (BigAuto) |    1   | PK  id (BigAutoField)  |
|     name (Char)  |--------| FK  category_id        |
|     description  |   1..* |     title (CharField)  |
|     created_at   |        |     description (Text) |
+------------------+        |     priority (Char)    |
                            |     status (Char)      |
                            |     due_date (Date)    |
                            |     created_at (DT)    |
                            |     updated_at (DT)    |
                            +------------------------+

Relationship: Category (1) ---> Task (Many)
  - One category can have many tasks
  - Each task belongs to exactly one category
  - Deleting a category cascades and deletes all its tasks
"""

from django.db import models
from django.urls import reverse


class Category(models.Model):
    """
    Category model - groups related tasks together.

    Fields:
        name        : CharField (max 100) - unique category name
        description : TextField (optional) - brief description of the category
        created_at  : DateTimeField - auto-set when the category is created
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category_detail', kwargs={'pk': self.pk})

    def task_count(self):
        """Return the number of tasks in this category."""
        return self.tasks.count()


class Task(models.Model):
    """
    Task model - represents an individual task/to-do item.

    Fields:
        title       : CharField (max 200) - task title
        description : TextField (optional) - detailed description
        priority    : CharField with choices - LOW / MEDIUM / HIGH
        status      : CharField with choices - PENDING / IN_PROGRESS / COMPLETED
        due_date    : DateField (optional) - deadline for the task
        category    : ForeignKey to Category - the category this task belongs to
        created_at  : DateTimeField - auto-set on creation
        updated_at  : DateTimeField - auto-updated on save
    """

    class Priority(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        COMPLETED = 'COMPLETED', 'Completed'

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.MEDIUM,
    )
    status = models.CharField(
        max_length=15,
        choices=Status.choices,
        default=Status.PENDING,
    )
    due_date = models.DateField(null=True, blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='tasks',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('task_detail', kwargs={'pk': self.pk})
