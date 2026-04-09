import numpy as np
import matplotlib.pyplot as plt

def show_image_grid(images: list, titles: list, cols: int = 2):
    """
    Display a grid of images with titles.

    Args:
        images: List of NumPy arrays (can be color or grayscale)
        titles: List of strings, one per image
        cols: Number of columns in the grid
    """

    rows = (len(images) + cols - 1) // cols
    plt.figure(figsize=(5 * cols, 5 * rows))

    for i, (img, title) in enumerate(zip(images, titles)):
        plt.subplot(rows, cols, i + 1)
        if len(img.shape) == 2:  # Grayscale
            plt.imshow(img, cmap='gray')
        else:  # Color
            plt.imshow(img)
        plt.title(title)
        plt.axis('off')

    plt.tight_layout()
    plt.show()