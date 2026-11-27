from fastapi import FastAPI, File, UploadFile
import numpy as np
from io import BytesIO
import uvicorn 
from PIL import Image
import tensorflow as tf 
from fastapi.middleware.cors import CORSMiddleware
from tensorflow.keras.activations import softmax

MODEL = tf.keras.models.load_model(
    "/Users/sparsh_khare/Desktop/Potato Disease/saved_models/1.keras",
    custom_objects={"softmax_v2": softmax},
    compile=False
)


CLASS_NAMES= ['Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy']
app= FastAPI()


origins= [
    "http://localhost:3000",
    "http://localhost"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins= origins,
    allow_credentials= True,
    allow_methods= ["*"],
    allow_headers= ["*"]
)

@app.get("/ping")
async def ping():
    return 'hello, i am alive'

def read_file_as_img(data)-> np.ndarray:
    image= np.array(Image.open(BytesIO(data)))
    # but this model doesn't take a single image, it takes a batch of images so we have to make it a batch.
    image_batch= np.expand_dims(image,0)
    predictions = MODEL.predict(image_batch)
    predicted_class= CLASS_NAMES[np.argmax(predictions[0])]
    confidence= np.max(predictions[0])

    return {
        'class': predicted_class,
        'confidence':float(confidence)
    }

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image= read_file_as_img(await file.read())
    return image
    


if __name__== "__main__":
    uvicorn.run(app, host='localhost', port=8000)




    