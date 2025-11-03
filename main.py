import os
import asyncio
import asyncpg
from fastapi import FastAPI
from dotenv import load_dotenv

import os
import asyncio
import asyncpg
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Read database credentials from .env
DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")
DB_HOST = os.getenv("POSTGRES_HOST")
DB_PORT = os.getenv("POSTGRES_PORT")
DB_NAME = os.getenv("POSTGRES_DB")

# ✅ Skip SSL verification (still encrypted)
DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}?sslmode=require"
)

print(DATABASE_URL)
@app.get("/health/database")
async def check_db():
    try:
        conn = await asyncpg.connect(DATABASE_URL)
        await conn.execute("SELECT 1;")
        await conn.close()
        return {"status": "ok", "message": "Database connection successful"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/")
def home():
    return {"message": "FastAPI + asyncpg test running 🚀"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=59000, reload=True)
