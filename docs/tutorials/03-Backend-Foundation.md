# Module 03: The Backend Foundation

Welcome to the backend. In this module, we will establish the core structure of our application using **FastAPI** (for the web server) and **uv** (for dependency management), and we will automate our workflows using **just**.

A cornerstone of the Legacy Standard is that **code must be testable and linted.** We will configure `pytest` and `ruff` immediately.

______________________________________________________________________

## 1. Initializing the Project with `uv`

Ensure you are inside the `legacy-capstone` directory you created in Module 02. Let's initialize a new Python project.

Run the following command in your terminal:

```bash
uv init
```

This creates several files, most importantly the `pyproject.toml`. This file replaces `requirements.txt` and manages all our project dependencies.

### Adding Dependencies

We need FastAPI to serve the app, Uvicorn as our ASGI server to run FastAPI, and Ruff/Pytest for our quality checks.

Run:

```bash
uv add fastapi uvicorn
uv add --dev pytest ruff
```

*(Notice the `--dev` flag. Pytest and Ruff are development tools; they don't need to be installed in a production environment).*

______________________________________________________________________

## 2. Bootstrapping FastAPI

Let's write our first actual code. Create a new file in your root directory named `main.py`.

```bash
touch main.py
```

Open `main.py` in your IDE and add a simple FastAPI endpoint:

```python
from fastapi import FastAPI

app = FastAPI(title="Legacy Capstone API")

@app.get("/")
def read_root():
    return {"status": "success", "message": "Legacy Tech Stack Initialized"}
```

### Running the Server

You can run the server directly using `uvicorn`:

```bash
uv run uvicorn main:app --reload
```

Open your browser and navigate to `http://127.0.0.1:8000`. You should see your JSON response. Press `Ctrl+C` to stop the server.

______________________________________________________________________

## 3. Writing Your First Test

The Legacy Standard dictates that you **do not deploy without passing Pytest.** Let's write a test to prove our API works.

1. Create a `tests` directory and a test file:

```bash
mkdir tests
touch tests/test_main.py
```

2. Open `tests/test_main.py` and write the test using FastAPI's built-in TestClient:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "success", "message": "Legacy Tech Stack Initialized"}
```

Run the test:

```bash
uv run pytest
```

You should see a green success message.

______________________________________________________________________

## 4. Linting with Ruff

Formatting your code correctly isn't just about aesthetics; it prevents bugs and makes the codebase readable for your peers. We use **Ruff** because it is incredibly fast and replaces dozens of older tools (like Flake8, Black, and isort).

Run Ruff to check for errors:

```bash
uv run ruff check .
```

Run Ruff to format your code automatically:

```bash
uv run ruff format .
```

______________________________________________________________________

## 5. Orchestration: The `justfile`

Typing `uv run ruff format .` and `uv run uvicorn main:app --reload` repeatedly is tedious. We automate this using `just`.

Create a file named `justfile` (no extension) in your root directory:

```bash
touch justfile
```

Open the `justfile` and define our standard commands. **Note: `just` requires precise indentation (spaces or tabs both work, but be consistent).**

```justfile
# Run the development server
run:
    uv run uvicorn main:app --reload

# Run all tests
test:
    uv run pytest

# Run the linter and auto-formatter
lint:
    uv run ruff check . --fix
    uv run ruff format .

# Run the full suite (lint then test)
check: lint test
```

Now, instead of remembering long commands, you can simply type:

- `just run` (Starts the server)
- `just check` (Formats your code and runs all tests)

______________________________________________________________________

## 6. Update `AGENTS.md`

Your architecture has expanded, so your AI context must expand as well. Open your `AGENTS.md` and update the **Commands** section:

```markdown
## 4. Commands
We use `just` for task running.
- `just run` : Starts the FastAPI development server.
- `just test`: Runs the pytest suite.
- `just lint`: Auto-formats and checks code with Ruff.
- `just check`: Runs linting, then testing.
```

______________________________________________________________________

## The Audit: Your First Real Test

It is time to face the Legacy Mentor.

1. Open your AI Chat panel (Copilot or Gemini).
1. Ensure the AI is primed with the **Legacy Mentor** system instruction.
1. Paste the contents of your `AGENTS.md`, `pyproject.toml`, `justfile`, and `main.py` into the chat.
1. Tell the Mentor: *"Please perform a Compliance Audit on my backend foundation."*

**If the Mentor gives you a clean Compliance Report, proceed to Module 04: The Data Layer.** If it flags an anomaly, fix the code and try again!
