from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking
from .forms import BookingForm

# Create your views here.
# Create (C) and Read (R - single booking)
def book_table_view(request):
    """
    Handles both displaying the booking form (GET) and creating a new booking (POST).
    """
    if request.method == 'POST':
        # Create a new form instance with POST data
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            
            # If the user is logged in, link the booking to their account
            if request.user.is_authenticated:
                booking.user = request.user
            
            booking.save()
            messages.success(request, 'Your table has been successfully reserved! We will send a confirmation email shortly.')
            return redirect('home')
        else:
            messages.error(request, 'There was an error with your reservation. Please check your details and try again.')
    else:
        # Display an empty form
        form = BookingForm(initial={
            'name': request.user.get_full_name() if request.user.is_authenticated else '',
            'email': request.user.email if request.user.is_authenticated else '',
        })
        
    context = {
        'form': form
    }
    return render(request, 'booking/book_table.html', context)


@login_required
def my_bookings_view(request):
    """
    Read (R) - Displays a user's booking history.
    """
    # Fetch all bookings related to the logged-in user, ordered by date
    bookings = Booking.objects.filter(user=request.user).order_by('date', 'time')
    context = {
        'bookings': bookings
    }
    return render(request, 'booking/my_bookings.html', context)


@login_required
def update_booking_view(request, pk):
    """
    Update (U) - Allows a user to modify an existing booking.
    """
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, f'Booking #{pk} has been successfully updated.')
            return redirect('my_bookings')
        else:
            messages.error(request, 'Error updating your reservation. Please check your details.')
    else:
        form = BookingForm(instance=booking)
        
    context = {
        'form': form,
        'booking': booking
    }
    return render(request, 'booking/update_booking.html', context) # Need to create this new template

@login_required
def delete_booking_view(request, pk):
    """
    Delete (D) - Allows a user to cancel a booking.
    """
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    
    if request.method == 'POST':
        booking.delete()
        messages.success(request, f'Booking #{pk} has been successfully cancelled.')
        return redirect('my_bookings')
    
    # Render a confirmation page before deleting (optional but good practice)
    context = {'booking': booking}
    return render(request, 'booking/delete_booking.html', context) # Need to create this new template