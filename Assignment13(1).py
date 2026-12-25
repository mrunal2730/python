def rectangle_area(length, width):
    return length * width


def main():
    length = float(input())
    width = float(input())
    print(rectangle_area(length, width))


if __name__ == "__main__":
    main()