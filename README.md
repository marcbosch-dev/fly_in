*This project has been created as part of the 42 curriculum by mbosch.*

# Fly-in

# Description
This project focuses on real-time routing for multiple drones simultaneously as they cross a series of zones from the start zone to the final zone. They must always respect each zone's drone capacity and route selection priority, making the turn count as short and efficient as possible while avoiding dead ends, infinite loops, and restricted zones.



# Instructions
This project requires a `Makefile` to streamline development and execution.

To get the most out of it, here is a step-by-step guide covering every target from start to finish:

- **`install`** (`uv sync`): Installs and synchronizes the project dependencies with the environment.
- **`run`** (`uv run python3 main.py $(FILE)`): Runs the application with the specified input file. 
    Example: `make run FILE=maps/easy/01_linear_path.txt`.
- **`debug`** (`uv run python3 -m pdb main.py`): Starts the application under Python's interactive debugger (`pdb`). Common interactive commands: `n` / `next` (execute current line), `s` / `step` (step into a function), `c` / `continue` (resume until next breakpoint), `b <line>` / `break <line>` (set a breakpoint), `p <expr>` (print expression value), `l` / `list` (show surrounding source code), `w` / `where` (show call stack), and `q` / `quit` (exit debugger).
- **`clean`** (`find . -name "__pycache__" -exec rm -rf {} +` and `find . -name ".mypy_cache" -exec rm -rf {} +`): Removes generated `__pycache__` directories and `.mypy_cache` files.
- **`lint`** (`uv run flake8 . --exclude=.venv && uv run mypy main.py --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs`): Runs code style checks with `flake8` (excluding `.venv`) and static type checks on `main.py` with `mypy`.
- **`lint-strict`** (`uv run flake8 . --exclude=.venv && uv run mypy main.py --strict`): Runs `flake8` together with strict `mypy` type checking on `main.py`.

# Resources
During the development of this project, notes and discussions covering Python concepts as well as project architecture decisions were used to guide the implementation.

Regarding AI usage, the only AI-assisted code involved in this project was used to review errors in self-written code or to quickly apply `flake8` formatting and lint rules.

# Algorithm
The mathematical method to be implemented is a set of well-known algorithms combined with a series of additional implementations that enable real-time computation and drone decision-making to reach their final destination in the minimum number of turns, without causing unnecessary congestion or abandoning viable paths in favor of seemingly shorter routes.

The backend of this project relies on multiple algorithms running in distinct phases to compute each drone's path from the start to the end:

1. **Graph pruning:** Build the graph with dead ends and blocked zones removed.
2. **Reverse Dijkstra:** Run a reverse Dijkstra algorithm to compute the number of turns (steps) from each zone to the end.
3. **Space-time A\* with a reverse lookup table:** Plan each drone's route sequentially using a reservation/lookup table so it accounts for the paths chosen by earlier drones.