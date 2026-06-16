import copy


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
                return [row_idx, col_idx]

    raise ValueError(f"Cannot find {char} in grid. Look in help for meaning.")


def get_possible_moves(
    grid: list[str],
    current_location: list[int],
    previous_locations: list[list[int]] | None = None,
) -> list[int]:
    moves = []
    # generate next possible moves
    curr_y, curr_x = current_location
    moves.append([curr_y, curr_x + 1])
    moves.append([curr_y, curr_x - 1])
    moves.append([curr_y + 1, curr_x])
    moves.append([curr_y - 1, curr_x])

    # proove them
    move_ii = 0
    while (move_ii < len(moves) and len(moves)) > 0:
        move_ii = move_ii if move_ii >= 0 else 0
        next_y, next_x = moves[move_ii]

        if (
            next_x < 0
            or next_y < 0
            or next_x > len(grid[0]) - 1
            or next_y > len(grid) - 1
        ):  # prevent going out of map range
            moves.remove(moves[move_ii])
            move_ii -= 1
            continue

        if (
            previous_locations
        ):  # exclude where path comming from / do not make step back
            for prev_location in previous_locations:
                prev_y, prev_x = prev_location
                if prev_x == next_x and prev_y == next_y:
                    moves.remove(moves[move_ii])
                    move_ii -= 1
                    continue

        if grid[next_y][next_x] == "#":
            moves.remove(moves[move_ii])
            move_ii -= 1
            continue
        move_ii += 1

    return moves


def find_paths(grid: list[str], start: list[int], end: list[int]):
    paths = []
    for move in get_possible_moves(grid, start):
        paths.append([start, move])

    paths_researched = False

    # while len(paths) > 0 and (not paths_researched):
    paths_researched = True

    for path in paths:
        if path[len(path) - 1 != end]:
            paths_researched = False

    ii = 0
    while ii < 15:
        paths_researched = True
        for path in paths:
            if path[len(path) - 1] != end:
                paths_researched = False

        for path_ii, path in enumerate(paths):
            print(path_ii, path)
            buff = copy.deepcopy(path)
            moves = get_possible_moves(grid, path[len(path) - 1], path)
            if len(moves) == 0:  # test
                paths.remove(path)
            if path[len(path) - 1] != end:
                # print(path[len(path) - 1], end)
                for move_ii, move in enumerate(moves):
                    if move_ii == 0:
                        path.append(move)
                    else:
                        deep_buff = copy.deepcopy(buff)
                        deep_buff.append(move)
                        paths.append(deep_buff)

        ii += 1
    print("------")
    for path_ii, path in enumerate(paths):
        print(path_ii, path)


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
        # print(get_possible_moves(grid, [0, 0], [[0, 1], [1, 0]]))
        find_paths(grid, start_location, end_location)

        return True
    except ():
        print("Cannot read the file")
        return False


process_file("input.txt")
