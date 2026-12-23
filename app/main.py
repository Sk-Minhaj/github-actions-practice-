from fastapi import FastAPI

# This is a fast api app

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/health")
def health():
    return {"Status": "Ok"} 
