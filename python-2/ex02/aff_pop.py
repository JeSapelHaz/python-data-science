import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from load_csv import load


def to_number(text) -> float:
    """Convert a text like "3.25M", "10k" or "1.4B" to a number."""
    text = str(text)
    if text.endswith("k"):
        return float(text[:-1]) * 1000
    if text.endswith("M"):
        return float(text[:-1]) * 1000000
    if text.endswith("B"):
        return float(text[:-1]) * 1000000000
    return float(text)


def millions(value, position) -> str:
    """Write a number of the y axis in millions, like 20M."""
    return f"{value / 1000000:.0f}M"


def get_country(data, country: str):
    """Return the years and populations of a country, 1800 to 2050."""
    line = data[data["country"] == country]
    if line.empty:
        raise AssertionError(f"{country} not found")

    years = []
    values = []
    for column in data.columns:
        if column != "country" and int(column) <= 2050:
            years.append(int(column))
            values.append(to_number(line[column].values[0]))
    return years, values


def main():
    """Compare the population of Belgium and France."""
    data = load("population_total.csv")
    if data is None:
        return

    try:
        years1, values1 = get_country(data, "Belgium")
        years2, values2 = get_country(data, "France")
    except Exception as error:
        print(f"Error: {error}")
        return

    plt.plot(years1, values1, label="Belgium", color="blue")
    plt.plot(years2, values2, label="France", color="green")

    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")

    # graduations y a 20M 40M 60M
    plt.yticks([20000000, 40000000, 60000000])
    # ecrire en M (graduations + souris)
    plt.gca().yaxis.set_major_formatter(FuncFormatter(millions))
    # graduations x tous les 40 ans
    plt.xticks(range(1800, 2051, 40))

    plt.legend(loc="lower right")
    plt.show()


if __name__ == "__main__":
    main()
