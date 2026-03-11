from fastapi import FastAPI
from app.routers import auth_router

app = FastAPI(title="Auth Server")

# Include auth routes
app.include_router(auth_router.router)

@app.get("/")
async def root():
    return {"status": "auth server running"}