
---

### 2. `main.py`
Click **Add file > Create new file**, name it `main.py`, and paste:

```python
"""Minimal sample CLI application."""


def greet(name: str) -> str:
    """Return a formatted greeting message."""
    clean_name = name.strip() or "World"
    return f"Hello, {clean_name}! Your sample project is running properly."


def main() -> None:
    print("=== Sample Python Greeting App ===")
    user_input = input("Enter your name (or press Enter for default): ")
    print(greet(user_input))


if __name__ == "__main__":
    main()
