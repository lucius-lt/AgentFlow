
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ResearchRequest(BaseModel):  #importing basemodel to define the strcture of incomming dta

    topic: str # this whole class telling backend that +a research request must contain a topic field with a string value


@app.get("/")
def home():
    return {"message": "Welcome to AgentFlow!"}


@app.post("/research")   #endpoint created which accepts POST request at /research
def create_research(request: ResearchRequest): #reads the json req body , validate it with the class that is ResearchRequest and give the function validated ans
    return {
        "message": "Research request received!",
        "topic": request.topic
    }
#pydantic checks data for validation that incorrect data could not reach the rest of our application and xause problems