# Module 04: The Data Layer

Every serious application needs a database. In the Legacy Tech Stack, we do not use lightweight solutions like SQLite for production, nor do we pollute our host machines with manual database installations.

We use **PostgreSQL** with the **PostGIS** extension (for spatial data), and we run it isolated inside a **Podman** container.

In this module, you will learn how to spin up a containerized database and connect it to your FastAPI backend.

______________________________________________________________________

## 1. The Podman Container

Instead of typing long Podman commands every time we want to start our database, we declare our infrastructure using a `docker-compose.yml` file. (Podman is compatible with Docker Compose specifications).

Ensure you are in your `legacy-capstone` directory. Create a new file:

```bash
touch docker-compose.yml
```

Open `docker-compose.yml` and paste the following configuration:

```yaml
version: '3.8'

services:
  db:
    image: postgis/postgis:15-3.4
    container_name: legacy_db
    environment:
      - POSTGRES_USER=legacy_user
      - POSTGRES_PASSWORD=legacy_pass
      - POSTGRES_DB=legacy_capstone
    ports:
      - "5432:5432"
    volumes:
      - postgis_data:/var/lib/postgresql/data
    restart: unless-stopped

volumes:
  postgis_data:
```

### What does this do?

- It pulls the official PostgreSQL image pre-loaded with PostGIS.
- It sets up a default user, password, and database.
- It maps port `5432` from inside the container to your local machine.
- It creates a *volume* (`postgis_data`) so your data isn't erased if the container is destroyed.

______________________________________________________________________

## 2. Automating the Database with Just

Let's add commands to our `justfile` so we can easily start, stop, and destroy our database.

Open your `justfile` and append these new commands at the bottom:

```justfile
# Start the database container in the background
db-up:
    podman compose up -d

# Stop the database container
db-down:
    podman compose down

# Destroy the database container and wipe all data volumes
db-nuke:
    podman compose down -v
```

*(Windows WSL2 users: If `podman compose` is not recognized, you may need to run `sudo apt-get install podman-compose` first).*

Start your database now:

```bash
just db-up
```

______________________________________________________________________

## 3. Connecting FastAPI to the Database

We need a way for Python to talk to PostgreSQL. The standard tools for this are `SQLAlchemy` (for executing queries) and `psycopg2` (the actual database driver).

Add these dependencies using `uv`:

```bash
uv add sqlalchemy psycopg2-binary
```

Let's test the connection. Create a new file called `database.py`:

```bash
touch database.py
```

Open `database.py` and write the connection logic:

```python
from sqlalchemy import create_engine, text

# Connection string matching our docker-compose.yml credentials
DATABASE_URL = "postgresql://legacy_user:legacy_pass@localhost:5432/legacy_capstone"

engine = create_engine(DATABASE_URL)

def check_db_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT PostGIS_Version();"))
            version = result.scalar()
            return {"status": "connected", "postgis_version": version}
    except Exception as e:
        return {"status": "failed", "error": str(e)}
```

______________________________________________________________________

## 4. Exposing the Database Status

Now, let's update our `main.py` API to report whether the database is successfully connected.

Open `main.py` and modify it:

```python
from fastapi import FastAPI
from database import check_db_connection

app = FastAPI(title="Legacy Capstone API")

@app.get("/")
def read_root():
    return {"status": "success", "message": "Legacy Tech Stack Initialized"}

@app.get("/health")
def health_check():
    db_status = check_db_connection()
    return {
        "api": "healthy",
        "database": db_status
    }
```

Start your server (`just run`) and navigate to `http://127.0.0.1:8000/health`.
You should see a successful connection message and the version of PostGIS currently running in your container!

______________________________________________________________________

## 5. Update `AGENTS.md`

Your infrastructure has expanded to include a database container. Let's update the AI context.

1. Add your new `just` commands (`db-up`, `db-down`, `db-nuke`) to the **Commands** section in `AGENTS.md`.
1. Update the **Project Map** section to explicitly list your new files:

```markdown
## 5. Project Map
- `main.py`: The FastAPI application and endpoints.
- `database.py`: Database connection and SQLAlchemy engine.
- `docker-compose.yml`: Podman infrastructure definition.
- `justfile`: Task runner commands.
```

______________________________________________________________________

## The Audit

It is time once again to face the Legacy Mentor.

Open your AI Chat panel. Using the Legacy Mentor system prompt, paste your updated `AGENTS.md`, `justfile`, `docker-compose.yml`, and `database.py`.

Tell the Mentor: *"Please perform a Compliance Audit on my Data Layer implementation."*

If the Mentor flags an anomaly regarding your Podman usage, your credentials, or your SQLAlchemy implementation, fix the code and resubmit. If you receive a clean report, congratulations. Your foundation is solid.

Proceed to **Module 05: The Dynamic Frontend**.
