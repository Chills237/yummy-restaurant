from django.shortcuts import render
from .models import Category, Dish

# Note: This is now a simplified view as the main 'menu_view' is in pages/views.py
# If you wanted a dedicated /menu/ category view, you would use this file.

# For now, let's keep the menu logic centralized in the pages app as provided in the last step.
# This file can be used for future Category-specific views.
# We will ensure the pages/views.py is the main menu logic point.

# If you had dedicated menu detail or CRUD, it would go here.
# For now, we only need the models/admin to populate the data.

# Create your views here.
