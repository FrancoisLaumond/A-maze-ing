from typing import Any


def print_path(grid: list[list[dict[str, Any]]],
               entry: tuple[int, int],
               exit: tuple[int, int]) -> str:
    '''Calculates the shortest path from the
    entry to the exit of the maze using BFS'''
    directions = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    start_x, start_y = entry
    end_x, end_y = exit

    visited = {(start_x, start_y)}
    previous = {}
    to_explore = [(start_x, start_y)]

    while to_explore:
        current_x, current_y = to_explore.pop(0)
        if (current_x, current_y) == (end_x, end_y):
            break
        for direction, (move_x, move_y) in directions.items():
            if not grid[current_y][current_x][direction]:
                next_x = current_x + move_x
                next_y = current_y + move_y
                if (next_x, next_y) not in visited:
                    visited.add((next_x, next_y))
                    previous[(next_x, next_y)] = (current_x,
                                                  current_y,
                                                  direction)
                    to_explore.append((next_x, next_y))

    if (end_x, end_y) not in visited:
        print("ERROR ENTRY OR EXIT NOT IN THE MAZE")
        return ""

    path = []
    current = (end_x, end_y)
    while current != (start_x, start_y):
        prev_x, prev_y, direction = previous[current]
        path.append(direction)
        current = (prev_x, prev_y)
    path.reverse()
    return ("".join(path))
