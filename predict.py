import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

model = load_model("model.h5")

def predict_image(img_path):
    img = image.load_img(img_path, target_size=(128,128))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    prediction = model.predict(img_array) 
    print("Raw Prediction:", prediction[0][0])  
    if prediction[0][0] < 0.5:
        return "Diseased"
    else:
        return "Healthy"