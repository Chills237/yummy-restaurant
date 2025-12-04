from django.db import models

# Create your models here.
class Chef(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100) # e.g., Head Chef, Pastry Chef
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='chefs/images/')
    twitter_url = models.URLField(max_length=200, blank=True)
    facebook_url = models.URLField(max_length=200, blank=True)
    instagram_url = models.URLField(max_length=200, blank=True)
    linkedin_url = models.URLField(max_length=200, blank=True)
    is_featured = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    quote = models.TextField()
    image = models.ImageField(upload_to='testimonials/images/')
    rating = models.IntegerField(default=5, choices=[(i, i) for i in range(1, 6)])

    def __str__(self):
        return f"Quote by {self.name}"

class ContactMessage(models.Model):
    """Stores messages submitted via the Contact form."""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"