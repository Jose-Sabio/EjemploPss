from calculator import add

def test_add_simple_numbers():
    a, b = 2, 3
    result = add(a, b)
    assert result == 5

def test_add_negative_numbers():
    assert add(-1, -1) == -2