install:
	uv sync

run:
	uv run python3 main.py $(FILE)

debug:
	uv run python3 -m pdb main.py

clean:
	find . -name "__pycache__" -exec rm -rf {} +
	find . -name ".mypy_cache" -exec rm -rf {} +

lint:
	uv run flake8 . --exclude=.venv && uv run mypy main.py --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	uv run flake8 . --exclude=.venv && uv run mypy main.py --strict