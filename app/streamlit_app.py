import streamlit as st
import sys
import cv2
import numpy as np
from PIL import Image

from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent / 'src'))  # Add src folder to path

from loader import load_image
from transform import bgr_to_rgb, to_grayscale
from filters import apply_gaussian_blur, detect_edges, apply_sepia, rotate_image

# ---- Page Config ----
st.set_page_config(page_title="CV Image Toolkit", layout="wide")
st.title("🖼️ Computer Vision Image Processing Toolkit")
st.markdown("Upload an image and apply computer vision filters in real time.")

# ---- File Uploader ----
uploaded_file = st.file_uploader(
    "Upload an image", 
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    # Convert uploaded file to numpy array (OpenCV format)
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image_bgr = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    image_rgb = bgr_to_rgb(image_bgr)

    # ---- Sidebar Controls ----
    st.sidebar.title("⚙️ Filter Options")
    
    show_gray = st.sidebar.checkbox("Show Grayscale")
    show_edges = st.sidebar.checkbox("Show Edges")
    show_blur = st.sidebar.checkbox("Show Gaussian Blur")
    show_sepia = st.sidebar.checkbox("Show Sepia")
    show_rotate = st.sidebar.checkbox("Show Rotation")
    angle = st.sidebar.slider("Rotation Angle", 0, 360, 90)


    # ---- Display Original ----
    st.subheader("Original Image")
    st.image(image_rgb, use_container_width=True)

    # ---- Apply & Display Selected Filters ----
    st.subheader("Filtered Results")
    cols = st.columns(5)  # Create 5 columns for filters
    if show_gray:
        gray_image = to_grayscale(image_bgr)
        cols[0].image(gray_image, caption="Grayscale", use_container_width=True)
    if show_edges:
        edges_image = detect_edges(image_bgr)
        cols[1].image(edges_image, caption="Edges", use_container_width=True)
    if show_blur:
        blur_image = apply_gaussian_blur(image_bgr)
        cols[2].image(blur_image, caption="Gaussian Blur", use_container_width=True)
    if show_sepia:
        sepia_image = apply_sepia(image_bgr)
        cols[3].image(sepia_image, caption="Sepia", use_container_width=True)
    if show_rotate:
        rotated = rotate_image(image_bgr, angle)
        cols[4].image(bgr_to_rgb(rotated), 
                    caption="Rotated", 
                    use_container_width=True)
        

# To run this app, use the command: streamlit run app/streamlit_app.py