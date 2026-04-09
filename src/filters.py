import cv2
import numpy as np

def apply_gaussian_blur(image, kernel_size=(15,15)):
    """
    Apply Gaussian blur to the input image.
    
    Args:
        image: Input image as a NumPy array
        kernel_size: Size of the Gaussian kernel (must be odd and positive)
    
    Returns:
        Blurred image as a NumPy array
    """
    return cv2.GaussianBlur(image, kernel_size, 0)

def detect_edges(image, low_threshold=50, high_threshold=150):
    """
    Apply Canny edge detection to the input image.
    
    Args:
        image: Input image as a NumPy array
        low_threshold: Lower bound for hysteresis thresholding
        high_threshold: Upper bound for hysteresis thresholding
    
    Returns:
        Edge-detected image as a NumPy array
    """
    return cv2.Canny(image, low_threshold, high_threshold)

def apply_sepia(image):
    """
    Apply a sepia filter to the input image.
    
    Args:
        image: Input image as a NumPy array
    
    Returns:
        Sepia-filtered image as a NumPy array
    """
        # Convert BGR to RGB
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Convert to float so multiplication works correctly
    image_float = image_rgb.astype(np.float64)

    # Sepia kernel (for RGB)
    sepia_filter = np.array([
        [0.272, 0.534, 0.131],
        [0.349, 0.686, 0.168],
        [0.393, 0.769, 0.189]
    ])

    sepia_image = np.dot(image_float.reshape(-1, 3), sepia_filter.T).reshape(image.shape)
    sepia_image = np.clip(sepia_image, 0, 255).astype(np.uint8)

    return sepia_image

def rotate_image(image, angle):
    """
    Rotate the input image by a specified angle.
    
    Args:
        image: Input image as a NumPy array
        angle: Rotation angle in degrees (positive values rotate counter-clockwise)
    
    Returns:
        Rotated image as a NumPy array
    """
    (h, w) = image.shape[:2]
    center = (w // 2, h // 2)
    
    # Compute the rotation matrix
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    
    # Perform the rotation
    rotated_image = cv2.warpAffine(image, M, (w, h))
    
    return rotated_image