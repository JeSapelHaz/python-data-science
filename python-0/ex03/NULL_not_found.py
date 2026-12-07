from typing import Any


def NULL_not_found(object: Any) -> int:
    if object is None: # et pas == 
        print(f"Nothing: {object} {type(object)}")
    elif type(object) is float and object != object: # Nan est la seule valeur qui n'est pas égale à elle meme
        print(f"Cheese: {object} {type(object)}")
    elif type(object) is bool and object is False: # bool : False == 0 vaut True 
        print(f"Fake: {object} {type(object)}")
    elif type(object) is int and object == 0:
        print(f"Zero: {object} {type(object)}")
    elif type(object) is str and object == "":
        print(f"Empty: {type(object)}")
    else:
        print("Type not Found")
        return 1
    return 0
