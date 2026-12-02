def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))

    def count(current_day: int) -> None:
        if current_day > days:
            return
        print(f"Day {current_day}")
        count(current_day + 1)

    count(1)
    print("Harvest time!")
