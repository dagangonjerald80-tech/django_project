"""
URL patterns for the Task Management application.

URL Structure:
  /                         -> Dashboard (home)
  /categories/              -> Category list (READ)
  /categories/create/       -> Create category (CREATE)
  /categories/<pk>/         -> Category detail (READ)
  /categories/<pk>/delete/  -> Delete category (DELETE)
  /tasks/                   -> Task list (READ)
  /tasks/create/            -> Create task (CREATE)
  /tasks/<pk>/              -> Task detail (READ)
  /tasks/<pk>/delete/       -> Delete task (DELETE)
"""

from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Category URLs
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.category_create, name='category_create'),
    path('categories/<int:pk>/', views.category_detail, name='category_detail'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),

    # Task URLs
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/create/', views.task_create, name='task_create'),
    path('tasks/<int:pk>/', views.task_detail, name='task_detail'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),
]
