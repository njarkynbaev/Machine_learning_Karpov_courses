from fastapi import FastAPI, Depends 
import psycopg2
from psycopg2.extras import RealDictCursor
import uvicorn
import os
from dotenv import load_dotenv
app = FastAPI()


def get_db():
    with psycopg2.connect(
        user=os.environ.get("POSTGRES_USER"), 
        password=environ.get("POSTGRES_PASSWORD"),
        host=environ.get("POSTGRES_HOST"),
        port=environ.get("POSTGRES_PORT"),
        database=os.environ.get("POSTGRES_DATABASE")
    ) as conn:
        return conn

@app.get("/user")
def get_all_user(limit: int = 10, db = Depends(get_db)):
    with db.cursor(cursor_factory=RealDictCursor) as cursor:
        cursor.execute("""
            SELECT * 
            FROM "user"
            LIMIT %s
        """, (limit,))  
        return cursor.fetchall()
if __name__ == "__main__":
    load_dotenv()
    uvicorn.run(app)