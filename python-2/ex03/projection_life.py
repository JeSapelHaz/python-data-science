import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from load_csv import load


def short_number(value, position) -> str:
    """Write a number of the x axis in a short way, like 300 or 1k."""
    if value >= 1000:
        return f"{value / 1000:.3g}k"
    return f"{value:.3g}"


def main():
    """Show life expectancy vs GDP in 1900."""
    life = load("life_expectancy_years.csv")
    income = load(
        "income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    if life is None or income is None:
        return

    # index = nom du pays
    life = life.set_index("country")
    income = income.set_index("country")

    gdp_list = []
    life_list = []
    for country in life.index:
        # pays present dans les 2 fichiers
        if country in income.index:
            x = income.loc[country, "1900"]
            y = life.loc[country, "1900"]
            gdp_list.append(x)
            life_list.append(y)

    plt.scatter(gdp_list, life_list, label="Countries")
    plt.title("1900")
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life Expectancy")

    # axe x en log
    plt.xscale("log")
    # graduations x a 300 1k 10k
    plt.xticks([300, 1000, 10000])
    # ecrire 1k au lieu de 10^3 (+ souris)
    plt.gca().xaxis.set_major_formatter(FuncFormatter(short_number))
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
