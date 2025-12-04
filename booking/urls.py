from django.urls import path
from . import views

urlpatterns = [
    # Book a new table (Create)
    path('', views.book_table_view, name='book_table'), 
    
    # View all user's bookings (Read - List)
    path('my-bookings/', views.my_bookings_view, name='my_bookings'), 
    
    # Update a specific booking (Update)
    path('update/<int:pk>/', views.update_booking_view, name='update_booking'),
    
    # Delete/Cancel a specific booking (Delete)
    path('delete/<int:pk>/', views.delete_booking_view, name='delete_booking'), 
]