import math


def circle_area(radius):
    return math.pi * (radius ** 2)


def main():
    radius = float(input())
    print(circle_area(radius))


if __name__ == "__main__":
    main()