from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """Load the JPG/JPEG image at path, print its shape and return
    its pixels as a numpy array in RGB format.

    Print an error and return None if the image cannot be loaded.
    """
    try:
        if type(path) is not str:
            raise AssertionError("the path must be a string")
        if not path.lower().endswith((".jpg", ".jpeg")):
            raise AssertionError("only JPG and JPEG images are handled")
        image = Image.open(path)
        image = image.convert("RGB")
        array = np.array(image)
        print(f"The shape of image is: {array.shape}")
        return array
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except FileNotFoundError:
        print(f"Error: the file '{path}' does not exist")
    except Exception as e:
        print(f"Error: cannot load the image: {e}")
    return None


def main():
    """Small test of ft_load."""
    print(ft_load("landscape.jpg"))


if __name__ == "__main__":
    main()
