class Plant:
    name: str
    height: float
    plant_age: int
    growth_rate: float

    def grow(self) -> None:
        self.height += self.growth_rate

    def age(self, amount: int = 1) -> None:
        self.plant_age += amount

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.plant_age} days old")


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.plant_age = 30
    rose.growth_rate = 0.8
    rose.show()
    initial_height: float = rose.height
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {rose.height - initial_height:.1f}cm")


if __name__ == "__main__":
    main()