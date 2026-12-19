import pandas


def load(path: str) -> pandas.DataFrame:
    """Load a CSV file and print its dimensions.

    Return the data, or None if there is an error.
    """
    try:
        # check chemin .csv
        if not isinstance(path, str):
            raise AssertionError("path must be a string")
        if not path.endswith(".csv"):
            raise AssertionError("bad file format, need a .csv")

        data = pandas.read_csv(path)

        # shape = (lignes, colonnes)
        print(f"Loading dataset of dimensions {data.shape}")
        return data
    except Exception as error:
        print(f"Error: {error}")
        return None
