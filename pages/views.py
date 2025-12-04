from django.shortcuts import render
from chefs_testimonials.models import Chef, Testimonial
from menu.models import Category, Dish

# Create your views here.
def home_view(request):
    # Fetch data needed for all included sections on the home page
    context = {
        'chefs': Chef.objects.all()[:3], # Show only 3 featured chefs
        'testimonials': Testimonial.objects.all(),
        # Featured dishes for the hero/about section
        'featured_dishes': Dish.objects.filter(is_featured=True)[:6] 
    }
    return render(request, 'home.html', context)

def about_view(request):
    return render(request, 'about.html')

def menu_view(request):
    context = {
        'categories': Category.objects.all(),
        'dishes': Dish.objects.filter(is_available=True),
    }
    return render(request, 'menu.html', context)

# Simplified Contact and Gallery views for the core structure
def gallery_view(request):
    # In a real app, you'd fetch Gallery models here. For now, it relies on static images.
    return render(request, 'gallery.html')

def contact_view(request):
    # This view will use the chefs_testimonials app for form submission logic
    return render(request, 'contact.html')