def read_file(filename:str) -> list[str]:
    with open("input.txt") as file_in:
        lines = []
        for line in file_in:
            lines.append(line)

    return lines

def parse_file(lines:list[str]):
    grid=[]
    for l in lines:
        row = []
        for c in l.strip():
            match c:
                case ' ':
                    # do nothing whitespace
                    pass
                case 'S' | 'E' | '.' | '#':
                    row.append(c)
                case _:
                    raise ValueError(f"Wrong input character: {c!r}")

        grid.append(row)

    # validate dimensions if rectangle TODO:

    print(grid)

def  process_file(filename:str) -> bool:
    try:
        print(filename)
        lines = read_file(filename)
        parse_file(lines)
    except():
        print('Cannot read the file')

process_file('input.txt')