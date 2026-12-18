import pandas


def load(path: str) -> pandas.DataFrame:
    """Charge un fichier CSV et affiche ses dimensions.

    Renvoie le tableau (DataFrame) ou None en cas d'erreur.
    """
    try:
        # verifier que le chemin est bien une chaine qui finit par .csv
        if not isinstance(path, str):
            raise AssertionError("path must be a string")
        if not path.endswith(".csv"):
            raise AssertionError("bad file format, need a .csv")

        # lire le fichier (pandas fait tout le travail)
        data = pandas.read_csv(path)

        # data.shape donne (nombre de lignes, nombre de colonnes)
        print(f"Loading dataset of dimensions {data.shape}")
        return data
    except Exception as error:
        print(f"Error: {error}")
        return None
