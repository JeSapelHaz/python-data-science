from typing import Any


def NULL_not_found(object: Any) -> int:
    # None -> is, pas ==
    if object is None:
        print(f"Nothing: {object} {type(object)}")
    # nan != nan
    elif type(object) is float and object != object:
        print(f"Cheese: {object} {type(object)}")
    # attention False == 0 est vrai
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
