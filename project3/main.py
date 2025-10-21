import cv2
import numpy as np
import streamlit as st
from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2,
    preprocess_input,
    decode_predictions,
) # machine learning models that are already trained
from PIL import Image

def load_model():
    model = MobileNetV2(weights="imagenet")
    return model

def preprocess_image(image): # preprocess the image to fit the model input requirements for the MobileNetV2 model
    img = np.array(image) # Convert PIL image to numpy array of bunch of pixels
    img = cv2.resize(img, (224, 224)) # Resize the image to 224x224 pixels
    img = preprocess_input(img) # Preprocess the image for Mobile
    img = np.expand_dims(img, axis=0) # Add an extra dimension to make it (1, 224, 224, 3)
    return img

def classify_image(model, image):
    try:
        preprocessed_image = preprocess_image(image)
        predictions = model.predict(preprocessed_image)
        decoded_predictions = decode_predictions(predictions, top=3)[0] # Get top 3 predictions, we grab just the first element

        return decoded_predictions
    except Exception as e:
        print(f"Error occurred while classifying image: {e}")
        return None
    
def main():
    st.set_page_config(page_title="AI Image Classifier", page_icon="🤖", layout="centered")
    st.title("AI Image Classifier 🤖")
    st.write("Upload an image, and the AI model will classify it for you!")

    @st.cache_resource # caching the resources that are expensive to load and that are frequently used
    def load_cached_model():
        return load_model()
    
    model = load_cached_model()

    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"]) # file uploader widget
    if uploaded_file is not None:
        image = st.image(
            uploaded_file, caption="Uploaded Image", use_container_width=True
        )
        btn = st.button("Classify Image")

        if btn:
            with st.spinner("Classifying..."):
                image = Image.open(uploaded_file)
                predictions = classify_image(model, image)

                if predictions:
                    st.subheader("Predictions:")
                    for _, label, score in predictions:
                        st.write(f"**{label}**: {score * 100:.2f}%")

if __name__ == "__main__":
    main()