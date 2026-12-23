from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=50)
    
    class Meta:
        verbose_name_plural = 'categories'
        
    def __str__(self):
        return f'Category - {self.name}'
    

class Cookie(models.Model):
    name = models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='cookies')
    description = models.TextField(max_length=200)
    price = models.PositiveBigIntegerField()
    image = models.ImageField(upload_to='cookies/')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(max_length=50, unique=True)

    def __str__(self):
        return f'Cookie - {self.name} - {self.price}'
