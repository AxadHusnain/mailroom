# mailroom: our practice project for Chapter 13 (Programming Fundamentals).
# Run it with:  uv run python main.py


def greet(name: str) -> str:
    return "Hello from " + name + "!"


print(greet("mailroom"))
