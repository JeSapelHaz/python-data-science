import matplotlib.pyplot as plt
from load_csv import load


def main():
    """Affiche l'esperance de vie de la Belgique au fil des annees."""
    data = load("life_expectancy_years.csv")
    if data is None:
        return

    country = "Belgium"

    # garder seulement la ligne du pays (comme un "if" sur chaque ligne)
    line = data[data["country"] == country]
    if line.empty:
        print(f"Error: {country} not found")
        return

    # les colonnes (sauf "country") sont les annees
    years = []
    values = []
    for column in data.columns:
        if column != "country":
            years.append(int(column))
            values.append(line[column].values[0])

    plt.plot(years, values)
    plt.title(f"{country} Life expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    plt.show()


if __name__ == "__main__":
    main()
