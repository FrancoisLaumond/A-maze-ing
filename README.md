*This activity has been created as part of the 42 curriculum by flaumond, mmoskale*

## Description
This project is a Python maze generator. Its primary goal is to take a specific configuration file, dynamically generate a maze, and write the output to a file using a hexadecimal wall representation. The generator is capable of creating perfect mazes—mazes that contain exactly one unique path between the entry and exit points. Furthermore, the program features an interactive terminal interface to visually represent the generated maze, toggle its solution, and modify its appearance.

## Instructions
The project relies on a provided `Makefile` to handle compilation and execution tasks

1. Execution: Run `make run` to execute the script using the default configuration file. To run the program manually with a custom file, use the command: `python3 a_maze_ing.py config.txt`.
2. Debugging: Run `make debug` to launch the script with Python's built-in `pdb` debugger.
3. Linting: Execute `make lint` to verify code compliance with `flake8` and `mypy`. For a stricter validation, use `make lint-strict`.
4. Cleaning: Run `make clean` to automatically remove `__pycache__` and `.mypy_cache` directories.

Installing the Reusable Package:
To test the standalone maze generator module (mazegen), run the following commands at the root of the repository to build and test it in an isolated environment:

```bash
python3 -m venv test_venv
source test_venv/bin/activate
pip install mazegen-1.0.0-py3-none-any.whl
```

## Resources
1. Kruskal's algorithm to create a maze (https://codex.forge.apps.education.fr/en_travaux/labyrinthe_kruskal/)
2. AI was utilized strictly to explain the kruskal's algorithm to understand the core logic.  

## Configuration File Structure
The configuration file dictates the maze's parameters. It must be formatted as plain text with one **KEY=VALUE** pair per line. Empty lines and lines starting with **#** are treated as comments and ignored.

The mandatory keys are:
* WIDTH: The width of the maze (number of cells).
* HEIGHT: The height of the maze.
* ENTRY: The entry point coordinates in `x,y` format.
* EXIT: The exit point coordinates in `x,y` format.
* OUTPUT_FILE: The desired filename for the generated textual output.
* PERFECT: Boolean flag (`True` or `False`) indicating if the maze must be perfect.

Optional keys implemented:
* SEED: An integer to seed the randomizer for reproducible generation.

## Maze Generation Algorithm
The maze generation logic utilizes a randomized variation of **Kruskal's Algorithm**. It starts by treating every cell as an isolated space surrounded by four walls, assigning each cell a unique ID. It then creates a list of all internal adjacent walls and shuffles them. By iterating through this shuffled list, it checks the IDs of the two cells divided by the wall. If their IDs differ, the wall is destroyed, and the two respective cells (and any connected cells) are merged into the same ID.

### Why this algorithm?
Kruskal's Algorithm was chosen because it reliably produces a perfectly random spanning tree, ensuring no loops and full connectivity—which satisfies the requirements for a perfect maze. It is easily adaptable to a grid structure and guarantees that a path will exist between any two arbitrary points without requiring complex backtracking steps.

## Reusable Code Module
The core maze logic is decoupled into a standalone class named `MazeGenerator`, located in `Generate.py`, intended for use in future modules.

1. Instantiation: Import `MazeGenerator` and initialize it by passing a dictionary of parsed configurations: `generator = MazeGenerator(params_dict)`.
2. Structure Access: To generate the maze, call the `make_it()` method (which returns an initialized grid), followed by the `make_fusion(grid, walls)` method. The final generated structure is a 2D list of cell dictionaries. Each dictionary contains its internal ID and boolean values for its walls: `"N"`, `"E"`, `"S"`, and `"W"`.
3. Solution Access: You can extract a valid shortest path solution by importing `print_path` from `tester.py` and passing it the generated grid, entry point, and exit point.


## Team and Project Management
1. Roles: We divided the architecture into core logic and system management. mmoskale handled the file parsing, output formatting, configuration setup, Makefile creation, and documentation (README). flaumond took charge of the core algorithm by building the MazeGenerator class, along with the interactive visualization and routing logic.
2. Planning: The workflow evolved iteratively and collaboratively. Development began with mmoskale setting up the file parser and hex-output formatters to establish I/O rules. Once the structure was functional, flaumond implemented the Kruskal maze generator, followed lastly by the interactive ASCII visualization and routing algorithm.
3. What worked well & what could be improved: Separating the generation algorithm from the rendering loop worked extremely well, keeping the code clean and easily testable. However, the ID merging loop in `make_fusion()` currently iterates over the entire grid for every wall breach. Replacing this logic with a genuine data structure would significantly optimize performance for extremely large grids.
4. Tools Used: `Make`, `flake8` for style linting, `mypy` for static typing checks, and the standard Python `pdb` module for debugging state issues during the wall-merging phase.
