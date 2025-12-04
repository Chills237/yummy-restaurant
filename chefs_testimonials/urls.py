from django.urls import path
from . import views

urlpatterns = [
    # Example URL for a dedicated Chefs page if needed
    path('chefs/', views.chefs_list_view, name='chefs_list'),
    
    # URL to handle the contact form submission
    path('contact-submit/', views.handle_contact_form, name='contact_submit'),
]