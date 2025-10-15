# app.py
import streamlit as st
import numpy as np
import cv2
from PIL import Image
import easyocr

# ========== CONFIG ==========
st.set_page_config(page_title="License Plate Recognition (OCR)", layout="wide")
st.title("🚘 Indian License Plate Recognition")
st.markdown("Upload an image and automatically detect the license plate text using EasyOCR.")

# ========== IMAGE UPLOAD + OCR ==========
st.subheader("Upload Image for Recognition")
uploaded_file = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_np = np.array(image)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    gray = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)
    reader = easyocr.Reader(['en'])
    results = reader.readtext(gray)

    if results:
        text_detected = " ".join([res[1] for res in results])
        st.success(f"### 🔍 Detected License Plate Number: `{text_detected}`")
    else:
        st.warning("⚠️ No text detected. Try a clearer image.")

st.markdown("---")
st.markdown("Group members: Vinay Singasani (53), Prem Soni (56), Pawan Tiwari (62)")
