from django.db import models
from django.contrib.auth.models import User
from datetime import date, time

# Create your models here.
class Booking(models.Model):
    # Link booking to a User if logged in, but allow guests (null=True, blank=True)
    user = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='bookings'
    )
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    date = models.DateField()
    time = models.TimeField()
    people = models.IntegerField(default=1)
    message = models.TextField(blank=True, null=True)
    booked_at = models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField(default=False)

    class Meta:
        ordering = ('-date', 'time')
        # Constraint to ensure unique table slot (basic logic)
        unique_together = ('date', 'time', 'people') 

    def __str__(self):
        status = 'Confirmed' if self.is_confirmed else 'Pending'
        return f"{self.name} - {self.date} at {self.time} ({status})"