import matplotlib.pyplot as plt
from load_csv import load


def main():
    """Nuage de points : esperance de vie vs PIB en 1900."""
    life = load("life_expectancy_years.csv")
    income = load(
        "income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    if life is None or income is None:
        return

    # on met "country" comme index pour retrouver un pays par son nom
    life = life.set_index("country")
    income = income.set_index("country")

    gdp_list = []
    life_list = []
    for country in life.index:
        # le pays doit exister dans les deux fichiers
        if country in income.index:
            x = income.loc[country, "1900"]
            y = life.loc[country, "1900"]
            gdp_list.append(x)
            life_list.append(y)

    plt.scatter(gdp_list, life_list)
    plt.title("1900")
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life Expectancy")

    # echelle logarithmique sur X, avec les graduations du sujet
    plt.xscale("log")
    plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
    plt.show()


if __name__ == "__main__":
    main()
