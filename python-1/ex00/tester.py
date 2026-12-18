from give_bmi import give_bmi, apply_limit


def main():
    """Tester given by the subject, plus some error cases."""
    height = [2.71, 1.15]
    weight = [165.3, 38.4]

    bmi = give_bmi(height, weight)
    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))

    print("--- error cases ---")
    print(give_bmi([1.80, 1.70], [70]))
    print(give_bmi([1.80, "abc"], [70, 60]))
    print(give_bmi([0, 1.70], [70, 60]))
    print(give_bmi("1.80", [70]))
    print(apply_limit([22.5, "x"], 26))


if __name__ == "__main__":
    main()
