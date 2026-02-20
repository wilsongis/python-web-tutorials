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
