from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.database.database import get_supabase_client

@asynccontextmanager
async def lifespan(app:FastAPI):
    print("Starting The Server")
    try:
        app.state.supabase=await get_supabase_client()
        print("Supabase Client Initialised")
    except Exception as e:
        print(f"Supabase Initialisation Failed: {e}")
        raise
    try:
        yield
    finally:
        supabase=getattr(app.state,"supabase",None)
        if supabase is not None:
            try:
                await supabase.aclose()
                print("Supabae Client Closed Successfully")
            except Exception as e:
                print(f"Error Closing Supabase Client: {e}")
        print("Backend Shutting Down...")

app=FastAPI(lifespan=lifespan)


@app.get("/")
async def home():
    return {
        "success": True,
        "message": "Intelligent AI Attendance Backend is running!"
    }