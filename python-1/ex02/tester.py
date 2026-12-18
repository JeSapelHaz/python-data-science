from load_image import ft_load


def main():
    """Tester given by the subject, plus some error cases."""
    print(ft_load("landscape.jpg"))

    print("--- error cases ---")
    print(ft_load("nothing.jpg"))
    print(ft_load("tester.py"))
    print(ft_load(42))


if __name__ == "__main__":
    main()
