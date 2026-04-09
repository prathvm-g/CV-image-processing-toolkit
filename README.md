# 🖼️ CV Image Processing Toolkit

![Python](https://img.shields.io/badge/Python-3.11-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.9-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red)

A professional, modular Computer Vision toolkit that applies real-time 
image processing filters via an interactive web interface.
Built as part of the SkillArbitage Computer Vision in Action exercise.

---

## ✨ Features

- 🔲 **Grayscale Conversion** — Reduces image to single channel intensity
- 🔍 **Edge Detection** — Canny algorithm highlights object boundaries  
- 🌫️ **Gaussian Blur** — Smooths image by reducing high-frequency noise
- 🟤 **Sepia Filter** — Applies warm vintage tone via matrix transformation
- 🔄 **Rotation** — Rotates image by any angle using affine transformation

---

## 🗂️ Project Structure

    cv-image-processing-toolkit/
    │
    ├── src/
    │   ├── loader.py          # Image loading & validation
    │   ├── transforms.py      # BGR/RGB conversion, grayscale, resize
    │   ├── filters.py         # Blur, edges, sepia, rotation
    │   └── visualizer.py      # Matplotlib grid display
    │
    ├── app/
    │   └── streamlit_app.py   # Interactive web demo
    │
    ├── assets/
    │   └── sample_images/     # Sample test images
    │
    ├── notebooks/
    │   └── exploration.ipynb  # Pipeline exploration
    │
    ├── outputs/               # Saved results
    ├── tests/                 # Unit tests
    ├── requirements.txt
    └── .gitignore

---

## ⚙️ Setup & Installation

```bash
git clone https://github.com/prathvm-g/cv-image-processing-toolkit
cd cv-image-processing-toolkit
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux  
source .venv/bin/activate

pip install -r requirements.txt
```

---

## 🚀 Running the App

```bash
streamlit run app/streamlit_app.py
```

Then open `http://localhost:8501` in your browser.

---

## 📊 Sample Results

![App Demo](output/demo.png)

| Filter | Description |
|--------|-------------|
| Grayscale | Single channel, reduces complexity |
| Edges | Canny detection, highlights boundaries |
| Blur | Gaussian kernel, removes noise |
| Sepia | Matrix multiplication on RGB channels |
| Rotation | Affine transformation, any angle |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| OpenCV 4.9 | Image processing |
| NumPy 1.26 | Array operations |
| Matplotlib 3.8 | Visualization |
| Pillow 10.2 | Image I/O |
| Streamlit 1.32 | Web demo |

---

## 📄 License

MIT License — free to use and modify.

---

## 👨‍💻 Author
**Pratham Gupta**