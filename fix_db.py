import sqlite3
import os

db_path = os.path.join('instance', 'studytrack.db')
if not os.path.exists(db_path):
    db_path = 'studytrack.db'

def update_db():
    if os.path.exists(db_path):
        print(f"Updating database at {db_path}...")
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN bio VARCHAR(500)")
            conn.commit()
            print("Successfully added 'bio' column to 'users' table.")
        except sqlite3.OperationalError as e:
            if "duplicate column name" in str(e).lower():
                print("Column 'bio' already exists.")
            else:
                print(f"Error: {e}")
        finally:
            conn.close()
    else:
        print("Database not found. It will be created when you run the app.")

if __name__ == "__main__":
    update_db()
