import random
from typing import Any


class MazeGenerator():
    '''Generates a maze based on a provided set of configuration parameters'''
    def __init__(self, params: dict[str, Any]):
        '''Initializes the MazeGenerator with the provided parameters'''
        try:
            self.width = params["WIDTH"]
            self.height = params["HEIGHT"]
            self.entry = params["ENTRY"]
            self.exit = params["EXIT"]
            self.output = params["OUTPUT_FILE"]
            self.perfect = params["PERFECT"]
            self.seed = params.get("SEED")
            self.free_case = 0
        except Exception as e:
            print(f"ERROR : all information need for generate not found : {e}")

    def make_it(self) -> list[list[dict[str, Any]]]:
        '''Generates the initial uncarved maze grid'''
        LOGO = [
            "1000111",
            "1000001",
            "1110111",
            "0010100",
            "0010111",
        ]
        greed = []
        id_count = 0
        fits = self.height >= len(LOGO) + 2 and self.width >= len(LOGO[0]) + 2
        if not fits:
            print("The maze was too small to have the logo init !")
        top = (self.height - len(LOGO)) // 2
        left = (self.width - len(LOGO[0])) // 2
        for i in range(self.height):
            row = []
            for j in range(self.width):
                pi, pj = i - top, j - left
                if (fits
                        and 0 <= pi < len(LOGO)
                        and 0 <= pj < len(LOGO[0])
                        and LOGO[pi][pj] == "1"):
                    row.append({"id": 0,
                                "N": True, "E": True,
                                "S": True, "W": True})
                else:
                    id_count += 1
                    row.append({"id": id_count,
                                "N": True, "E": True,
                                "S": True, "W": True})
            greed.append(row)
        self.free_case = id_count
        return greed

    def make_list(self) -> list[tuple[int, int, str]]:
        '''Creates a list of all internal walls in the maze grid'''
        walls = []
        for i in range(self.height):
            for j in range(self.width):
                if j < self.width - 1:
                    walls.append((i, j, "E"))
                if i < self.height - 1:
                    walls.append((i, j, "S"))
        return walls

    def make_fusion(
                self,
                grid: list[list[dict[str, Any]]],
                walls: list[tuple[int, int, str]]
    ) -> list[list[dict[str, Any]]]:
        '''Carves paths through the maze using
        a randomized Kruskal's algorithm'''
        random.seed(self.seed)
        random.shuffle(walls)
        for (i, j, direction) in walls:
            if direction == "E":
                A = grid[i][j]
                B = grid[i][j + 1]
            else:
                A = grid[i][j]
                B = grid[i + 1][j]
            if A["id"] == 0 or B["id"] == 0:
                continue
            elif A["id"] == B["id"]:
                continue
            if direction == "E":
                A["E"] = False
                B["W"] = False
            else:
                A["S"] = False
                B["N"] = False
            old_id = B["id"]
            new_id = A["id"]
            for row in grid:
                for cell in row:
                    if cell["id"] == old_id:
                        cell["id"] = new_id
            self.free_case -= 1
            if self.free_case == 1:
                break
        return grid
