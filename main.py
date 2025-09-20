from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class PatientData(BaseModel):
    age: int
    drug_name: str

@app.post("/recommend")
def recommend_dosage(data: PatientData):
    # Placeholder logic
    return {"dosage": f"Recommended dosage for {data.drug_name} at age {data.age}"}
 