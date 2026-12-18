def test_equal_or_not_equal():
    assert 3 == 3
    assert 3 != 4

def test_instance():
    assert isinstance(3, int)
    assert isinstance("hello", str)

def test_boolean():
    validate = True
    assert validate is True
    assert validate is not False
    assert ('hello' == 'world') is False

def test_comparison():
    assert 5 > 3
    assert 3 < 5
    assert 5 >= 5
    assert 3 <= 3

def test_types():
    assert type(3) is int
    assert type("hello") is str
    assert type(True) is bool

def test_membership():
    assert 'h' in 'hello'
    assert 'x' not in 'hello'

def test_list():
    num_list = [1,2,3,4,5]
    any_list = [False, False]
    assert 1 in num_list
    assert 7 not in num_list
    assert all(num_list)
    assert not any(any_list)