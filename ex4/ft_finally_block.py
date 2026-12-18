#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message="A garden error occurred") -> None:
        super().__init__(message)


class PlantError(GardenError):
    ...


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(plants: list[str]) -> None:
    print("Opening watering system")
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as error:
        print(f"Caught PlantError: {error}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")
        print("\nCleanup always happens, even with errors!")


def main() -> None:
    print("=== Garden Watering System ===")
    valid_plants = ["Tomato", "Lettuce", "Carrots"]
    invalid_plants = ["Tomato", "lettuce", "Carrots"]
    print("\nTesting valid plants...")
    test_watering_system(valid_plants)
    print("\nTesting invalid plants...")
    test_watering_system(invalid_plants)


if __name__ == "__main__":
    main()
