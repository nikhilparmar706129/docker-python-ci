def greet(name: str = "DevOps") -> str:
    return f"Hello, {name}! CI pipeline is green."


if _name_ == "_main_":
    print(greet())
