from fastapi import FastAPI

from app.api.v1 import auth, invites


app = FastAPI(title="LEDLine Warranty Portal")


app.include_router(auth.router, prefix="/api/v1")
app.include_router(invites.router, prefix="/api/v1")


@app.get("/")
def health_check():
    return {"status": "ok"}