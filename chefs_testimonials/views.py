from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Chef, Testimonial, ContactMessage

# Create your views here.
def chefs_list_view(request):
    """Displays all chefs (used for the /chefs/ route)."""
    chefs = Chef.objects.filter(is_featured=True).order_by('name')
    return render(request, 'chefs_list.html', {'chefs': chefs})


def handle_contact_form(request):
    """Handles submission from the Contact section."""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Basic validation
        if not all([name, email, subject, message]):
            messages.error(request, 'All fields are required.')
            return redirect('home') # Redirect back to the home page (or contact page)

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        messages.success(request, 'Your message has been sent successfully. Thank you!')
        return redirect('home')
    
    # If accessed directly via GET, redirect to home.
    return redirect('home')