# greet

A tiny command-line greeter, built to practice the pull request workflow.

## Usage

```bash
python greet.py Ada
# Hello, Ada!

python greet.py
# Hello, stranger!
```

## Running tests

```bash
python -m pytest tests/
```

## How it works

`greet()` takes a name and returns a greeting string. If no name is given, it
falls back to a generic greeting.
