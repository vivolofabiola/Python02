#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abcdefg")
    elif operation_number == 1:
        5/0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        "hola" + 5
    print("Operation completed successfully")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for i in range(5):
        print(f"Testing operation {i}...")

        try:
            garden_operations(i)
        except ValueError as e:
            print(f"Caught ValueError: {e}")

        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")

        except (FileNotFoundError, TypeError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")
    print("\nAll error types tested successfully!")


def main() -> None:
    test_error_types()


if __name__ == "__main__":
    main()
