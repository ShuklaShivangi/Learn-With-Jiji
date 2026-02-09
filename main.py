from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise Exception("Supabase credentials not found")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI()

class AskRequest(BaseModel):
    query: str

@app.post("/ask-jiji")
def ask_jiji(data: AskRequest):
    if not data.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    
    supabase.table("queries").insert({
        "question": data.query
    }).execute()

    
    response = supabase.table("resources").select("*").execute()

    return {
        "answer": f"{data.query} is explained using curated learning resources.",
        "resources": response.data
    }
