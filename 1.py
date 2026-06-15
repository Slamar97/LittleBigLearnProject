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


def find_char_location(char: str, grid: list[str]) -> list[int]:
    for row_idx, row in enumerate(grid):
        for col_idx, col in enumerate(row):
            if col == char:
                return [col_idx, row_idx]

    raise ValueError(f"Cannot find {char} in grid. Look in help for meaning.")


def get_possible_moves(
    grid: list[str],
    current_location: list[int],
    previous_location: list[int] | None = None,
) -> list[int]:
    moves = []
    # generate next possible moves
    curr_x, curr_y = current_location
    moves.append([curr_x + 1, curr_y])
    moves.append([curr_x - 1, curr_y])
    moves.append([curr_x, curr_y + 1])
    moves.append([curr_x, curr_y - 1])

    # proove them
    move_ii = 0
    while move_ii < len(moves):
        next_x, next_y = moves[move_ii]
        if previous_location:  # exclude where path comming from / do not make step back
            prev_x, prev_y = previous_location
            if prev_x == next_x and prev_y == next_y:
                moves.remove(moves[move_ii])
                move_ii -= 1
                continue
        if (
            next_x < 0
            or next_y < 0
            or next_x > len(grid[0]) - 1
            or next_y > len(grid) - 1
        ):  # prevent going out of map range
            moves.remove(moves[move_ii])
            move_ii -= 1
            continue
        move_ii += 1

    return moves


def find_paths(grid: list[str], start: list[int], end: list[int]):
    paths = []
    # TODO:


def process_file(filename: str) -> bool:
    try:
        print(filename)
        lines = read_file(filename)
        grid = parse_file(lines)
        print_grid(grid)
        start_location = find_char_location("S", grid)
        print("Start location: ", start_location)
        end_location = find_char_location("E", grid)
        print("End location: ", end_location)

        # print(get_possible_moves(grid, [0, 0]))
        # print(get_possible_moves(grid, [4, 3]))
        # print(get_possible_moves(grid, [0, 0], [0, 1]))

        return True
    except ():
        print("Cannot read the file")
        return False


process_file("input.txt")
