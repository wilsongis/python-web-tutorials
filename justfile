# Serve the documentation locally
docs-serve:
    uv run mkdocs serve

# Build the documentation into static HTML
docs-build:
    uv run mkdocs build

# Format and lint markdown files (if using a markdown linter) or python scripts
lint:
    uv run ruff check . --fix
    uv run ruff format .
