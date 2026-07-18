def area (length, width):
    print(str(length * width) + " Square Feet")
    return length * width


def main():
    house = area (30, 60)
    yard = area (50, 60)
    total = house + yard
    print(str(total) + " Total Square Feet")

main()