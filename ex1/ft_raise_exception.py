#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp = int(temp_str)

    if temp >= 0 and temp <= 40:
        return temp
    elif temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    else:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")


def test_temperature(temperature: str) -> None:
    try:
        num = input_temperature(temperature)
        print(f"Temperature is now {num}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: '{error}'")


def main() -> None:
    print("=== Garden Temperature ===\n")
    test_temperature("25")
    test_temperature("abc")
    test_temperature("100")
    test_temperature("-50")
    print("\nAll tests completed - program didn't crash")


if __name__ == "__main__":
    main()
