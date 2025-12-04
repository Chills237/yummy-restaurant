from django import forms
from .models import Booking
from django.utils import timezone

class BookingForm(forms.ModelForm):
    """
    Form for creating and updating table reservations.
    The form uses Django's built-in date and time inputs for simplicity 
    and adds Bootstrap classes for styling.
    """
    class Meta:
        model = Booking
        # We don't include 'user' or 'is_confirmed' as they are set by the view/admin
        fields = ['name', 'email', 'phone', 'date', 'time', 'people', 'message']
        
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Phone'}),
            
            # Use Django's built-in DateInput and TimeInput, customized for Bootstrap
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            
            'people': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '# of People', 'min': 1, 'max': 10}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Any special requests?'}),
        }

    # Add custom validation if needed (e.g., check if the date is in the future)
    def clean_date(self):
        date = self.cleaned_data.get('date')

        if date and date < timezone.now().date():
            raise forms.ValidationError("You cannot book a date in the past.")
        
# Optional: don’t allow booking too far in the future (e.g. 6 months)
        # from datetime import timedelta
        # if date > timezone.now().date() + timedelta(days=180):
        #     raise forms.ValidationError("Bookings can only be made up to 6 months in advance.")

        return date

    def clean(self):
        cleaned_data = super().clean()
        date = cleaned_data.get('date')
        time = cleaned_data.get('time')

        # Optional: prevent double booking (very basic version)
        if date and time:
            if Booking.objects.filter(date=date, time=time).exists():
                raise forms.ValidationError("This time slot is already booked. Please choose another.")
        
        return cleaned_data