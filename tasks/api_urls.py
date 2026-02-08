"""
DRF Router-based URL configuration for the Task Management API.

URL Structure (all under /api/ prefix):
  GET    /api/                   -> API Root (browsable API home)
  GET    /api/categories/        -> List all categories      (READ)
  POST   /api/categories/        -> Create a new category    (CREATE)
  GET    /api/categories/{id}/   -> Retrieve a category      (READ)
  PUT    /api/categories/{id}/   -> Full update a category   (UPDATE)
  PATCH  /api/categories/{id}/   -> Partial update category  (UPDATE)
  DELETE /api/categories/{id}/   -> Delete a category        (DELETE)
  GET    /api/tasks/             -> List all tasks           (READ)
  POST   /api/tasks/             -> Create a new task        (CREATE)
  GET    /api/tasks/{id}/        -> Retrieve a task          (READ)
  PUT    /api/tasks/{id}/        -> Full update a task       (UPDATE)
  PATCH  /api/tasks/{id}/        -> Partial update a task    (UPDATE)
  DELETE /api/tasks/{id}/        -> Delete a task            (DELETE)
"""

from rest_framework.routers import DefaultRouter
from .api_views import CategoryViewSet, TaskViewSet

# DefaultRouter automatically generates URL patterns for ViewSets
# and provides a browsable API root at /api/
router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = router.urls
