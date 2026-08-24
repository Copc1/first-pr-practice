"""A tiny command-line greeter."""

import sys


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    if not name:
        return "Hello, stranger!"
    return f"Hello, {name}!"


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    print(greet(name))


if __name__ == "__main__":
    main()
