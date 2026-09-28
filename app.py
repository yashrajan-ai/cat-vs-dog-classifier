import streamlit as st
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model
from huggingface_hub import hf_hub_download
import tensorflow as tf

model_path = hf_hub_download(
    repo_id = "yashrajan/cat_vs_dog_classifier",
    filename ="cat_dog_model.keras"
)
st.title("Cat vs Dog Classifier")
model = tf.keras.models.load_model(model_path)

uploaded_file = st.file_uploader(
    "Upload an image of Cat or Dog",
    type= ["jpeg","jpg","png"]
)
if uploaded_file is not None :
    img = Image.open(uploaded_file).convert("RGB")
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("### Uploaded Image")
        st.image(img, use_container_width=True)

    img = img.resize((150,150))
    img_array = np.array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)



    prediction = model.predict(img_array, verbose= 0)[0][0]
    with col2:
        if prediction >= 0.5:
            animal = "Dog"
            confidence = prediction
        else:
            animal = "Cat"
            confidence = 1 - prediction
        st.markdown("### Predicted Animal : " f"{animal}")
        prediction_image = img
        #(
        #     "images/dog_image.jpg"
        #     if animal == "Dog"
        #     else "images/cat_image.jpg"
        # )
        st.image(prediction_image, use_container_width=True)
        st.metric("Confidence", f"{confidence * 100 : .2f}%")
    
