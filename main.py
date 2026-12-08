def main():
    size = int(input("enter grid size (1-8): "))

    if size < 1 or size > 8:
        print("invalid grid size.")
        return

    corner = input("enter starting corner (TL, TR, BL, BR): ").upper()
    stop = int(input("enter stopping number: "))

    grid = [[0 for j in range(size)] for i in range(size)]

    for i in range(size):
        for j in range(size):
            if corner == "TL":
                value = i + j + 1
            elif corner == "TR":
                value = i + (size - 1 - j) + 1
            elif corner == "BL":
                value = (size - 1 - i) + j + 1
            elif corner == "BR":
                value = (size - 1 - i) + (size - 1 - j) + 1
            else:
                print("invalid corner.")
                return

            if value <= stop:
                grid[i][j] = value

    for row in grid:
        print(row)

if __name__ == "__main__":
    main()