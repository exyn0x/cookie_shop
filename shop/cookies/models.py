from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=50)

class Cookie(models.Model):
    name = models.CharField(max_length=50)
    category = models.ForeignKey(on_delete=models.PROTECT, related_name='cookies')
    description = models.TextField(max_length=200)
    price = models.PositiveBigIntegerField()
    image = models.ImageField(upload_to='static/img/cookies')
    is_available = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(max_length=50)

    def __str__(self):
        return f'{self.name} - {self.price}'
