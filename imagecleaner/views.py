# imagecleaner/views.py
from django.shortcuts import render
from .forms import ImageUploadForm
from .models import UploadedImage
from rembg import remove
from PIL import Image
import io
from django.core.files.base import ContentFile

def index(request):
    form = ImageUploadForm()
    image_obj = None

    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            # Save the original image to the database
            image_obj = form.save()

            # Read raw bytes from the uploaded image file
            input_bytes = image_obj.original.read()  # ✅ This gives rembg what it expects

            # Remove background using rembg
            output_bytes = remove(input_bytes)

            # Convert output bytes to a PIL image
            output_image = Image.open(io.BytesIO(output_bytes))

            # Save the processed image to the model
            buffer = io.BytesIO()
            output_image.save(buffer, format='PNG')
            image_obj.processed.save(f"processed_{image_obj.id}.png", ContentFile(buffer.getvalue()))
            image_obj.save()

    # Render the form and (if available) the images
    return render(request, 'imagecleaner/index.html', {'form': form, 'image_obj': image_obj})
