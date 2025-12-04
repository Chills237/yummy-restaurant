from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ('name',)

    def __str__(self):
        return self.name

class Dish(models.Model):
    category = models.ForeignKey(
        Category, 
        related_name='dishes', 
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=150)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    # Using 'media/' prefix in upload_to, which relies on MEDIA_ROOT
    image = models.ImageField(upload_to='dishes/images/', blank=True, null=True) 
    is_featured = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = "Dishes"
        ordering = ('price',)

    def __str__(self):
        return self.name