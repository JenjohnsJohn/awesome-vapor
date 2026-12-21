def valid(quantity):
    return type(quantity) is int and 1 <= quantity <= 50


if __name__ == "__main__":
    assert valid(1) and valid(50)
    assert not valid(51) and not valid(0)
    assert not valid(True) and not valid("2")
    print("All examples passed")
