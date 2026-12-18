#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message="A garden error occurred") -> None:
        super().__init__(message)


class PlantError(GardenError):
    ...


class WaterError(GardenError):
    ...


def check_plant() -> None:
    raise PlantError("The tomato plant is wilting!")


def check_water() -> None:
    raise WaterError("Not enough water in the tank!")


def test_garden() -> None:
    try:
        check_plant()
    except GardenError as error:
        print(f"Caught GardenError: {error}")


def test_plant() -> None:
    try:
        check_plant()
    except PlantError as error:
        print(f"Caught PlantError: {error}\n")


def test_water() -> None:
    try:
        check_water()
    except WaterError as error:
        print(f"Caught WaterError: {error}\n")


def test_all_garden_errors() -> None:
    try:
        check_plant()
    except GardenError as error:
        print(f"Caught GardenError: {error}")
    try:
        check_water()
    except GardenError as error:
        print(f"Caught GardenError: {error}")


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing PlantError...")
    test_plant()
    print("Testing WaterError...")
    test_water()
    print("Testing catching all garden errors...")
    test_all_garden_errors()

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
