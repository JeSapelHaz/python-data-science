def get_mean(numbers):
    """Moyenne : somme des nombres divisee par leur nombre."""
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)


def get_median(numbers):
    """Mediane : la valeur du milieu de la liste triee."""
    data = sorted(numbers)
    size = len(data)
    middle = size // 2
    if size % 2 == 1:
        return data[middle]
    return (data[middle - 1] + data[middle]) / 2


def get_quartile(numbers):
    """Quartiles : valeurs a 25% et 75% de la liste triee."""
    data = sorted(numbers)
    size = len(data)
    q1 = data[size // 4]
    q3 = data[(size * 3) // 4]
    return [float(q1), float(q3)]


def get_var(numbers):
    """Variance : moyenne des carres des ecarts a la moyenne."""
    mean = get_mean(numbers)
    total = 0
    for n in numbers:
        total = total + (n - mean) ** 2
    return total / len(numbers)


def get_std(numbers):
    """Ecart-type : racine carree de la variance."""
    return get_var(numbers) ** 0.5


def ft_statistics(*args: any, **kwargs: any) -> None:
    """Calcule les statistiques demandees dans kwargs sur les args."""
    numbers = list(args)

    for key in kwargs:
        action = kwargs[key]

        # sans nombres, on ne peut rien calculer
        if len(numbers) == 0:
            print("ERROR")
        elif action == "mean":
            print(f"mean : {get_mean(numbers)}")
        elif action == "median":
            print(f"median : {get_median(numbers)}")
        elif action == "quartile":
            print(f"quartile : {get_quartile(numbers)}")
        elif action == "std":
            print(f"std : {get_std(numbers)}")
        elif action == "var":
            print(f"var : {get_var(numbers)}")
