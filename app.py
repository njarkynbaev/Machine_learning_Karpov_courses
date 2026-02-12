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

def config():
    with open("params.yaml", "r") as f:
        return yaml.safe_load(f)
    
    
    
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
    
    
@app.get("/user/likes")

def get_user_feed(user_id: int, limit: int=10, conn: connection = Depends(get_app), config: dict = Depends(config)):
    with conn.cursor() as cur:
        cur.execture(
            """
            SELECT * 
            FROM feed_action
            WHERE user_id = %(user_id)s
                AND time >= %(start_date)s
            ORDER BY time
            LIMIT %(limit)s)
            """, 
            {"user_id": user_id, "limit": limit, "start_date": config["feed_start_date"]}
        )
        return cur.fetchall()