class Plant:

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self.name = name
        self._height = 0.0
        self._plant_age = 0

        self.set_height(height)
        self.set_age(plant_age)

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._plant_age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._plant_age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._plant_age = age


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()

    rose.set_height(25.0)
    print(f"Height updated: {rose.get_height():.0f}cm")

    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days")
    print()

    rose.set_height(-5.0)
    rose.set_age(-10)
    print()

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
