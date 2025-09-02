# imagecleaner/models.py
from django.db import models

class UploadedImage(models.Model):
    # Stores the original uploaded image
    original = models.ImageField(upload_to='originals/')
    
    # Stores the processed image with background removed
    processed = models.ImageField(upload_to='processed/', blank=True, null=True)

    def __str__(self):
        return f"Image {self.id}"
