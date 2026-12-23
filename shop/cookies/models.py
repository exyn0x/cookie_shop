from django.db import models

# Create your models here.

class Cookie(models.Model):
    name = models.CharField(max_length=50, blank=False)
    price = models.PositiveBigIntegerField(blank=False)
