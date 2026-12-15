from setuptools import setup


def main():
    """Build the ft_package package."""
    setup(
        name="ft_package",
        version="0.0.1",
        description="A sample test package",
        url="https://github.com/JeSapelHaz/python-data-science",
        author="hbutt",
        author_email="hbutt@student.42belgium.be",
        license="MIT",
        packages=["ft_package"],
    )


if __name__ == "__main__":
    main()
