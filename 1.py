def read_file(filename: str) -> list[str]:
    with open("input.txt") as file_in:
        lines = []
        for line in file_in:
            lines.append(line)

    return lines


def parse_file(lines: list[str]):
    grid = []
    for l in lines:
        row = []
        for c in l.strip():
            match c:
                case " ":
                    # do nothing whitespace
                    pass
                case "S" | "E" | "." | "#":
                    row.append(c)
                case _:
                    raise ValueError(f"Wrong input character: {c!r}")

        grid.append(row)

    # validate dimensions if rectangle and not empty
    if not len(grid) > 0:
        raise ValueError(f"Character map is empty.")

    grid_length = len(grid[0])
    for row in grid:
        if len(row) != grid_length:
            grid_is_valid = False
            raise ValueError(f"Character map isn't rectangle.")
    return grid


def print_grid(grid: list[str]):
    ii = 0
    print("  ", end="")
    while ii <= len(grid):
        print(ii, end=" ")
        ii += 1
    print()
    for row_idx, row in enumerate(grid):
        print(row_idx, end=" ")
        for col in row:
            print(col, end=" ")
        print("")


def process_file(filename: str) -> bool:
    try:
        print(filename)
        lines = read_file(filename)
        grid = parse_file(lines)
        print_grid(grid)
        return True
    except ():
        print("Cannot read the file")
        return False


process_file("input.txt")
