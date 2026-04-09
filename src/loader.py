import cv2
import numpy as np
from pathlib import Path

Valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']

def load_image(image_path: str) -> np.ndarray:
    """
    Load an image from disk and validate it.
    
    Args:
        image_path: Path to the image file
        
    Returns:
        Image as NumPy array in BGR format
        
    Raises:
        FileNotFoundError: if path doesn't exist
        ValueError: if file is not a valid image
    """
    path = Path(image_path)

    # Step 1: Check if file exists — raise FileNotFoundError if not
    if not path.is_file():
        raise FileNotFoundError(f"Image file '{image_path}' not found.")
    
    # Step 2: Check extension is valid — raise ValueError if not
    ext = path.suffix.lower()
    if ext not in Valid_extensions:
        raise ValueError(f"Unsupported file format '{ext}'. Supported formats are: {', '.join(Valid_extensions)}")
    
    # Step 3: Load with cv2.imread()
    image = cv2.imread(str(image_path))
    if image is None:
        raise ValueError(f"Failed to load image from '{image_path}'. The file may be corrupted or not an image.")
    
    return image