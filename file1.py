import streamlit as st
import cv2

st.title("Machine Learning")
st.write("Hello World")
st.write("Deep Learning")

# Read image
img = cv2.imread("download.jpg")

# Check if image loaded successfully
if img is None:
    st.error("Image not found. Please check file path.")
else:
    # Convert BGR to RGB (OpenCV uses BGR)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Show original image
    st.image(img, caption="Original Image")

    st.write("Resize it")

    # Sliders
    height = st.slider("Select height:", 100, 1000, 300)
    width = st.slider("Select width:", 100, 1000, 300)

    # Resize image
    img1 = cv2.resize(img, (width, height))

    # Show resized image
    st.image(img1, caption="Resized Image")