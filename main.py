from agent_service import agent
from fastapi import FastAPI

app = FastAPI()


@app.post("/items/")
async def call_agent(message: str):
    return agent(message)