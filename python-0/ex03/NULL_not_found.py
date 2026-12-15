from typing import Any


def NULL_not_found(object: Any) -> int:
    # on compare None avec is, et pas ==
    if object is None:
        print(f"Nothing: {object} {type(object)}")
    # NaN est la seule valeur qui n'est pas égale à elle-même
    elif type(object) is float and object != object:
        print(f"Cheese: {object} {type(object)}")
    # bool est un sous-type de int : False == 0 vaut True
    elif type(object) is bool and object is False:
        print(f"Fake: {object} {type(object)}")
    elif type(object) is int and object == 0:
        print(f"Zero: {object} {type(object)}")
    elif type(object) is str and object == "":
        print(f"Empty: {type(object)}")
    else:
        print("Type not Found")
        return 1
    return 0
