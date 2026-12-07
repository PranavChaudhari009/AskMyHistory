import os
from pathlib import Path 
from sqlalchemy import create_engine,event,URL
from sqlalchemy.orm import sessionmaker

APP_DIR = Path(os.environ["APPDATA"])/"BrowserTracker"
DATA_DIR = APP_DIR/"data"

DATA_DIR.mkdir(parents=True,exist_ok=True)
DB_PATH = Path(
    os.getenv("BROWSERTRACKER_DB_PATH", str(DATA_DIR / "browsertracker.db"))
)

DATABASE_URL = URL.create(drivername="sqlite",database=str(DB_PATH))

engine = create_engine(DATABASE_URL,connect_args={"check_same_thread":False},echo=False)


@event.listens_for(engine, "connect")
def configure_sqlite(dbapi_connection, connection_record):

    cursor = dbapi_connection.cursor()

    try:
        cursor.execute("PRAGMA busy_timeout = 5000")
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.execute("PRAGMA journal_mode = WAL")
    finally:
        cursor.close()

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)        

def get_db():

    db = SessionLocal()

    try:
        yield db

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


from pathlib import Path

print("Database location:", Path(engine.url.database).resolve())        