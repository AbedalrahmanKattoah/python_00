def recursive_fun(x: int) -> int:
    if x <= 0:
        return (0)
    recursive_fun(x-1)
    print(f"Day {x}")


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    recursive_fun(days)
