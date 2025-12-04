from django.urls import path
from . import views

# Since the primary /menu/ page view is in the 'pages' app, 
# this file is currently empty, but included to prevent a crash.
# You can add URLs here later for things like /menu/dish-detail/ or /menu/category-detail/
urlpatterns = [
    # Example for future expansion:
    # path('detail/<int:pk>/', views.dish_detail_view, name='dish_detail'),
]