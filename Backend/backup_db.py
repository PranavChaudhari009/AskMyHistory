import sqlite3
from database.connection import DB_PATH

backup_path = DB_PATH.with_suffix(".backup.db")

source = sqlite3.connect(str(DB_PATH))
destination = sqlite3.connect(str(backup_path))

try:
    source.backup(destination)
    print("Backup created:", backup_path)

finally:
    source.close()
    destination.close()