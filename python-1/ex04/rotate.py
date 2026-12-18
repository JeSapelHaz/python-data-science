import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def cut_square(image):
    """Return a 400x400 square of the image (the face of the animal),
    keeping only one color channel (so the image becomes grey)."""
    # image[rows, columns, channels]
    return image[100:500, 450:850, 0:1]


def transpose(square):
    """Return the transpose of square, done by hand without any library:
    the pixel at (row, column) goes to (column, row)."""
    nb_rows = len(square)
    nb_columns = len(square[0])

    # create an empty result with the sizes swapped
    result = []
    for column in range(nb_columns):
        new_row = []
        for row in range(nb_rows):
            # square[row][column] is [value], we keep only the value
            new_row.append(square[row][column][0])
        result.append(new_row)
    return result


def main():
    """Load animal.jpeg, cut a square, transpose it, print and display it."""
    try:
        image = ft_load("animal.jpeg")
        if image is None:
            return

        square = cut_square(image)
        print(f"The shape of image is: {square.shape}")
        print(square)

        # np.array() only converts our list to an array to print it nicely
        rotated = np.array(transpose(square))
        print(f"New shape after Transpose: {rotated.shape}")
        print(rotated)

        plt.imshow(rotated, cmap="gray")
        plt.show()
    except KeyboardInterrupt:
        print()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
