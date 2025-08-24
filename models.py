from django.db import models


class home(models.Model):
    name = models.CharField(max_length=100)  # For h3 titles
    description = models.TextField(blank=True, null=True)  # Optional
    price = models.DecimalField(max_digits=6, decimal_places=2)  # e.g. 9999.99
    image = models.ImageField(upload_to='menu_images/')  # Stores images in MEDIA folder

    def __str__(self):
        return self.name
