install:
	uv sync

run:
	uv run	python3 main.py

debug:
	uv run python3 -m pdb main.py

clean:
	find . -name "__pycache__" -exec rm -rf {} +
	find . -name ".mypy_cache" -exec rm -rf {} +
	find . -name ".venv" -exec rm -rf {} +
	find . -name "output_maze.txt" -exec rm {} +

lint:
	uv run flake8 . --exclude=.venv && mypy main.py --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	uv run flake8 . --exclude=.venv && mypy main.py --strict