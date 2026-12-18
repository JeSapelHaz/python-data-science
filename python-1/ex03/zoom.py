import matplotlib.pyplot as plt
from load_image import ft_load


def zoom(image):
    """Return a 400x400 zoom on the face of the animal, keeping only
    one color channel (so the image becomes grey)."""
    # image[rows, columns, channels]
    # rows 100 to 500, columns 450 to 850, only the first channel (red)
    return image[100:500, 450:850, 0:1]


def main():
    """Load animal.jpeg, print it, zoom on it, print and display the zoom."""
    try:
        image = ft_load("animal.jpeg")
        if image is None:
            return
        print(image)

        zoomed = zoom(image)
        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)

        # imshow needs a 2D array (400, 400) for a grey image,
        # so we remove the last dimension of size 1
        plt.imshow(zoomed[:, :, 0], cmap="gray")
        plt.show()
    except KeyboardInterrupt:
        print()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
