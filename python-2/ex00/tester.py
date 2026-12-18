from load_csv import load


def main():
    """Teste la fonction load."""
    print(load("life_expectancy_years.csv"))
    print(load("nexiste_pas.csv"))
    print(load("tester.py"))


if __name__ == "__main__":
    main()
