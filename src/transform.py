import cv2
import numpy as np

def bgr_to_rgb(image: np.ndarray) -> np.ndarray:
    """
    Convert an image from BGR to RGB color space.
    
    Args:
        image: Input image in BGR format as a NumPy array

    Returns:
        Image in RGB format as a NumPy array
    """
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

def to_grayscale(image: np.ndarray) -> np.ndarray:
    """
    Convert an image to grayscale.
    
    Args:
        image: Input image as a NumPy array

    Returns:
        Grayscale image as a NumPy array
    """
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

def resize_image(image: np.ndarray, width: int, height: int) -> np.ndarray:
    """
    Resize an image to the specified width and height.
    
    Args:
        image: Input image as a NumPy array
        width: Desired width of the output image
        height: Desired height of the output image

    Returns:
        Resized image as a NumPy array
    """
    return cv2.resize(image, (width, height))