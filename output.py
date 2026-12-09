from typing import Any


def calculate_hex(cell: dict[Any, Any]) -> str:
    '''Calculates the hexadecimal representation of a maze cell's walls'''
    value = 0
    if cell.get("N"):
        value += 1
    if cell.get("E"):
        value += 2
    if cell.get("S"):
        value += 4
    if cell.get("W"):
        value += 8

    return hex(value)[2:].upper()


def export_maze(maze: list[list[dict[str, Any]]],
                entry: tuple[int, int],
                exit_pos: tuple[int, int],
                path: str, filename: str) -> None:
    '''Exports the generated maze layout,
    entry/exit points, and solution path to a file'''
    try:
        with open(filename, 'w') as f:
            for row in maze:
                row_string = ""
                for cell in row:
                    row_string += calculate_hex(cell)
                f.write(row_string + "\n")
            f.write("\n")
            f.write(f"{entry[0]},{entry[1]}\n")
            f.write(f"{exit_pos[0]},{exit_pos[1]}\n")
            f.write(f"{path}\n")
    except Exception as e:
        print(e)
