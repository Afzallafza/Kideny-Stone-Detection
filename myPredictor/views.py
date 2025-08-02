from django.shortcuts import render
from .forms import ImageUploadForm
from django.apps import apps
from django.core.files.storage import FileSystemStorage
from PIL import Image
import numpy as np

def preprocess_image(image):

    img = Image.open(image).convert("L").resize((40, 60))
    arr = np.array(img).flatten()
    return arr.reshape(1, -1) 


def predict_view(request):
    prediction = None
    uploaded_image = None

    if request.method == "POST":
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            img_file = form.cleaned_data["image"]

            fs = FileSystemStorage()
            filename = fs.save(img_file.name, img_file)
            uploaded_image = fs.url(filename)

            processed_img = preprocess_image(img_file)

            model = apps.get_app_config('myPredictor').model

            prediction = model.predict(processed_img)[0]
    else:
        form = ImageUploadForm()

    return render(request, "predict.html", {
        "form": form,
        "prediction": prediction,
        "uploaded_image": uploaded_image
    })
