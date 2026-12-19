import matplotlib.pyplot as plt
from load_image import ft_load


def zoom(image):
    """Return a 400x400 zoom on the face of the animal, keeping only
    one color channel (so the image becomes grey)."""
    # [lignes, colonnes, couleur]
    # 400x400 sur la tete, que le rouge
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

        # imshow veut du 2D pour le gris
        # donc j enleve la derniere dim
        plt.imshow(zoomed[:, :, 0], cmap="gray")
        plt.show()
    except KeyboardInterrupt:
        print()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
