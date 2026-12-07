class Plant:

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self.name = name
        self._height = 0.0
        self._plant_age = 0
        self.growth_rate = 0.8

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

    def grow(self, days: int = 1) -> None:
        self.set_height(self._height + self.growth_rate * days)

    def age(self, days: int = 1) -> None:
        self.set_age(self._plant_age + days)


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 plant_age: int, color: str) -> None:
        super().__init__(name, height, plant_age)
        self.color = color
        self.is_blooming = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self.is_blooming:
            print(f" {self.name} has not bloomed yet")
        else:
            print(f" {self.name} is blooming beautifully!")

    def bloom(self) -> None:
        print(f"[asking the {self.name.lower()} to bloom]")
        self.is_blooming = True


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 plant_age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, plant_age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self.name.lower()} to produce shade]")
        print(f"{self.__class__.__name__} {self.name} now produces "
              f"a shade of {self._height}cm long and "
              f"{self.trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float,
                 plant_age: int, harvest_season: str) -> None:
        super().__init__(name, height, plant_age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0.0
        self.growth_rate = 2.1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value:g}")

    def grow(self, days: int = 1) -> None:
        super().grow(days)
        self.nutritional_value += days * 0.5

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += days * 0.5

    def grow_and_age(self, days: int = 1) -> None:
        print(f"[make {self.name.lower()} grow and age for {days} days]")
        self.grow(days)
        self.age(days)


def main() -> None:
    print("=== Garden Plant Types ===")
    rose = Flower("Rose", 15.0, 10, "red")
    print(f"=== {rose.__class__.__name__}")
    rose.show()
    rose.bloom()
    rose.show()
    print()

    oak = Tree("Oak", 200.0, 365, 5.0)
    print(f"=== {oak.__class__.__name__}")
    oak.show()
    oak.produce_shade()
    print()

    tomato = Vegetable("Tomato", 5.0, 10, "April")
    print(f"=== {tomato.__class__.__name__}")
    tomato.show()
    tomato.grow_and_age(20)
    tomato.show()


if __name__ == "__main__":
    main()
