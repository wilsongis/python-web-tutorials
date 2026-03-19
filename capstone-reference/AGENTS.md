# AGENTS.md

## 1. Project Identity
**Name:** Legacy Capstone Project (Reference Solution)
**Purpose:** A student roster application to demonstrate mastery of the Global Tech Stack.

## 2. Global Tech Stack
- **Frontend:** Jinja2 + HTMX + Tailwind CSS
- **Backend:** Python 3.x + FastAPI
- **Database:** PostgreSQL with PostGIS
- **Tooling:** uv, specify (spec-kit), just, podman
- **Linting:** Ruff
- **Testing:** Pytest

## 3. Dos and Don'ts
- **DO:** Use `uv` for all dependency management.
- **DO NOT:** Use `pip` directly.
- **DO:** Format all code with Ruff before committing.
- **DO NOT:** Write heavy client-side JavaScript (use HTMX attributes instead).

## 4. Commands
We use two command layers.

Spec-driven workflow (`spec-kit`):
- `/speckit.constitution`: Define and maintain project principles.
- `/speckit.specify`     : Define feature requirements and outcomes.
- `/speckit.plan`        : Produce technical implementation plans.
- `/speckit.tasks`       : Generate actionable implementation tasks.
- `/speckit.implement`   : Execute the generated tasks.

Execution workflow (`just`):
- `just run`     : Starts the FastAPI development server.
- `just test`    : Runs the pytest suite.
- `just lint`    : Auto-formats and checks code with Ruff.
- `just check`   : Runs linting, then testing.
- `just db-up`   : Starts the database container in the background.
- `just db-down` : Stops the database container.
- `just db-nuke` : Destroys the database container and wipes all data volumes.

## 5. Project Map
- `AGENTS.md`: The source of truth for the AI and developers.
- `main.py`: The FastAPI application and endpoints.
- `database.py`: Database connection and SQLAlchemy engine.
- `docker-compose.yml`: Podman infrastructure definition.
- `justfile`: Task runner commands.
- `pyproject.toml`: Dependency definitions managed by uv.
- `tests/`: Directory containing all pytest files.
- `templates/`: Directory containing Jinja2 HTML templates.
  - `base.html`: The master layout and script imports.
  - `index.html`: The homepage.
  - `roster.html`: The capstone roster feature.
- `spec artifacts/`: Constitution, specification, plan, and tasks used to drive implementation.

## 6. Resources
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [HTMX Documentation](https://htmx.org/docs/)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Just Command Runner](https://just.systems/man/en/)
- [uv Package Manager](https://github.com/astral-sh/uv)
- [spec-kit](https://github.com/github/spec-kit)
