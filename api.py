from fastapi import FastAPI

app = FastAPI(title="Testing API", description="just a simple thing", version="0.0.1")

@app.get("/")
async def root():
    return {"message": "Hello World"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api:app", reload=True)