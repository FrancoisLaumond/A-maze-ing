from typing import Any


def print_maze(grid: list[list[dict[str, Any]]],
               entry: tuple[int, int], exit: tuple[int, int],
               path_cells: set[tuple[int, int]] | None = None,
               cw: int = 3, color: str = "") -> None:
    '''Prints an ASCII representation of the maze to the standard output'''
    if path_cells is None:
        path_cells = set()
    height = len(grid)
    width = len(grid[0])
    reset = "\033[0m" if color else ""

    def paint(ch: str) -> str:
        return color + ch + reset if ch != " " else " "

    for i in range(height):
        top = ""
        for j in range(width):
            top += paint("•")
            top += paint("-" if grid[i][j]["N"] else " ") * cw
        top += paint("•")
        print(top)
        mid = ""
        for j in range(width):
            mid += paint("|") if grid[i][j]["W"] else " "
            if grid[i][j]["id"] == 0:
                c = "#"
            elif (j, i) == entry:
                c = "E"
            elif (j, i) == exit:
                c = "S"
            elif (j, i) in path_cells:
                c = "*"
            else:
                c = " "
            mid += c.center(cw)
        mid += paint("|") if grid[i][width - 1]["E"] else " "
        print(mid)
    bottom = ""
    for j in range(width):
        bottom += paint("•")
        bottom += paint("-" if grid[height - 1][j]["S"] else " ") * cw
    bottom += paint("•")
    print(bottom)
