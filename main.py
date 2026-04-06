from fastapi import FastAPI
from pydantic import BaseModel
from memory import get_agent

app = FastAPI()

class TripInput(BaseModel):
    query: str
    session_id: str  

@app.post("/trip")
def trip(req: TripInput):
    agent = get_agent(req.session_id)
    result = agent.run(req.query)

    return {
        "input": req.query,
        "output": result
    }