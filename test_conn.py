from sqlalchemy import text
from tokenmaster.db import engine

with engine.connect() as conn:
    print(conn.execute(text("SELECT COUNT(*) FROM requests")).scalar())