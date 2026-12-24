from app import greet


def test_greet_default():
    assert greet() == "Hello, DevOps! CI pipeline is green."


def test_greet_custom():
    assert greet("Nikhil") == "Hello, Nikhil! CI pipeline is green."
