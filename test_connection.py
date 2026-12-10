from sqlalchemy import create_engine, text
from db_config import CONNECTION_URL

engine = create_engine(CONNECTION_URL)

with engine.connect() as conn:
    print("Connected successfully")
    print("Database:", conn.execute(text("SELECT current_database();")).scalar())