from parsing import parsing
from Generate import MazeGenerator
from tester import print_path
from ascii import print_maze
from output import export_maze
from typing import Any
import sys


COLORS = ["\033[37m", "\033[31m", "\033[32m",
          "\033[33m", "\033[34m", "\033[36m"]


def make_path_cells(entry: tuple[int, int], path: str) -> set[tuple[int, int]]:
    '''Calculates the coordinates of all cells traversed in a given path'''
    moves = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    x, y = entry
    cells = {(x, y)}
    for d in path:
        dx, dy = moves[d]
        x, y = x + dx, y + dy
        cells.add((x, y))
    return cells


def new_maze(lab: MazeGenerator) -> tuple[Any, str, set[tuple[int, int]]]:
    '''Generates a new maze grid and computes its solution path'''
    grid = lab.make_it()
    grid = lab.make_fusion(grid, lab.make_list())
    path = print_path(grid, lab.entry, lab.exit)
    return grid, path, make_path_cells(lab.entry, path)


if __name__ == "__main__":
    try:
        dict_pars = parsing(sys.argv[1])
        lab = MazeGenerator(dict_pars)
        grid, path, path_cells = new_maze(lab)
        export_maze(grid, lab.entry, lab.exit, path, "output.txt")

        show_path = False
        color_idx = 0
        while True:
            print_maze(grid, lab.entry, lab.exit,
                       path_cells if show_path else None,
                       cw=3, color=COLORS[color_idx])
            print("\n1: régénérer   2: chemin on/off   "
                  "3: couleur   4: quitter")
            choice = input("Choix ? ").strip()

            if choice == "1":
                lab.seed = None
                grid, path, path_cells = new_maze(lab)
                export_maze(grid, lab.entry, lab.exit, path, "output.txt")
            elif choice == "2":
                show_path = not show_path
            elif choice == "3":
                color_idx = (color_idx + 1) % len(COLORS)
            elif choice == "4":
                break
    except Exception as e:
        print(f"Give a config files please : ({e})")
