from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello, Shanghai Travel API is running!"}

@app.get("/api/interests")
def interests():
    return {"interests": ["外滩", "豫园", "东方明珠塔"]}
