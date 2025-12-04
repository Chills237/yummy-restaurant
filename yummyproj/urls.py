"""
URL configuration for yummyproj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentication (login, register, profile, logout)
    path('accounts/', include('auth_app.urls')),            # ← standard & clean

    # Booking system
    path('booking/', include('booking.urls')),

    # Chefs & Testimonials
    path('chefs/', include('chefs_testimonials.urls')),        # ← cleaner URL

    # Menu app (if you have one)
    path('menu/', include('menu.urls')),

    # Main pages (home, about, menu, chefs, gallery, contact)
    path('', include('pages.urls')),

]

# THIS IS WHAT MAKES YOUR BEAUTIFUL DESIGN APPEAR
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)