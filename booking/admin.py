from django.contrib import admin
from .models import Booking

# Register your models here.
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'date', 'time', 'people', 'is_confirmed', 'booked_at')
    list_filter = ('is_confirmed', 'date', 'people')
    search_fields = ('name', 'email', 'phone')
    list_editable = ('is_confirmed',)
    readonly_fields = ('booked_at',)
    
    # Group fields in the admin detail view
    fieldsets = (
        ('Reservation Details', {
            'fields': ('user', 'date', 'time', 'people', 'is_confirmed')
        }),
        ('Contact Information', {
            'fields': ('name', 'email', 'phone', 'message', 'booked_at')
        }),
    )