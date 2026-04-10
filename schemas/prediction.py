from pydantic import BaseModel

class PredictionInput(BaseModel):
    age:int
    salary:float
    experience:int