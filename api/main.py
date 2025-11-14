from fastapi import FastAPI

app=FastAPI()

@app.get("/")
async def check_connection():
    return " the connection check is successful!"
