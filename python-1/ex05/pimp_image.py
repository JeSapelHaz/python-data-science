import matplotlib.pyplot as plt
import numpy as np


def show_image(array, title: str):
    """Display the image array in a window with the given title."""
    plt.imshow(array)
    plt.title(title)
    plt.show()


def is_image(array) -> bool:
    """Return True if array is a color image (height, width, 3)."""
    if type(array) is not np.ndarray or array.ndim != 3:
        print("Error: the argument must be a color image (h, w, 3)")
        return False
    if array.shape[2] != 3:
        print("Error: the argument must be a color image (h, w, 3)")
        return False
    return True


def ft_invert(array) -> np.ndarray:
    """Inverts the color of the image received."""
    if not is_image(array):
        return None
    # each color goes from 0 to 255: the opposite of x is 255 - x
    result = 255 - array
    show_image(result, "Invert")
    return result


def ft_red(array) -> np.ndarray:
    """Keeps only the red color of the image received."""
    if not is_image(array):
        return None
    # copy() so that the original image is not modified
    result = array.copy()
    # channel 0 = red, 1 = green, 2 = blue
    result[:, :, 1] = 0
    result[:, :, 2] = 0
    show_image(result, "Red")
    return result


def ft_green(array) -> np.ndarray:
    """Keeps only the green color of the image received."""
    if not is_image(array):
        return None
    result = array.copy()
    result[:, :, 0] = 0
    result[:, :, 2] = 0
    show_image(result, "Green")
    return result


def ft_blue(array) -> np.ndarray:
    """Keeps only the blue color of the image received."""
    if not is_image(array):
        return None
    result = array.copy()
    result[:, :, 0] = 0
    result[:, :, 1] = 0
    show_image(result, "Blue")
    return result


def ft_grey(array) -> np.ndarray:
    """Turns the image received into shades of grey."""
    if not is_image(array):
        return None
    result = array.copy()
    # a pixel is grey when red = green = blue,
    # so we copy the green channel into the red and blue channels
    result[:, :, 0] = result[:, :, 1]
    result[:, :, 2] = result[:, :, 1]
    show_image(result, "Grey")
    return result


def main():
    """Nothing to do when this file is run alone: use tester.py."""


if __name__ == "__main__":
    main()
