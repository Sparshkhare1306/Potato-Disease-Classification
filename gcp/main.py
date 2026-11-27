from google.cloud import storage
import tensorflow as tf
from PIL import Image
import numpy as np 
from tensorflow.keras.models import load_model

BUCKET_NAME= "potato_classification_sparsh"
CLASS_NAMES= ['Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy']

model= None 

def download_blob(bucket_name, source_blob_name, destination_file_name):
    """Downloads a blob from the bucket."""
    storage_client = storage.Client()
    bucket = storage_client.get_bucket(bucket_name)
    blob = bucket.blob(source_blob_name)

    blob.download_to_filename(destination_file_name)

    print(f"Blob {source_blob_name} downloaded to {destination_file_name}.")


def predict(request):
    global model
    if model is None:
        download_blob(
            BUCKET_NAME,
            "models/1.keras",
            "/tmp/1.keras"
        )
        # Use custom_objects mapping
        model = load_model(
        "/tmp/1.keras", 
        compile=False, 
        custom_objects={'softmax_v2': tf.keras.activations.softmax}
        )
    
    
    image= request.files["file"]

    image= np.array(Image.open(image).convert("RGB").resize((256,256)))

    image= image/255
    img_array= tf.expand_dims(image, 0)

    predictions= model.predict(img_array)


    predicted_class= CLASS_NAMES[np.argmax(predictions[0])]

    confidence= round(100* (np.max(predictions[0])),2)

    return {'class':predicted_class, "confidence": confidence}

