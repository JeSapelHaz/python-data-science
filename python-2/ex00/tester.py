from load_csv import load


def main():
    """Test load."""
    print(load("life_expectancy_years.csv"))
    print(load("not_found.csv"))
    print(load("tester.py"))


if __name__ == "__main__":
    main()
