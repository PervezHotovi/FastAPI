from fastapi import FastAPI
import json

app = FastAPI()


def load_data():
    with open("patients.json", "r") as f:
        data=json.load(f)
        return data
 


@app.get("/")
def hello():
    return {"message":"Well Come to Online Patient Management System"}

@app.get("/about")
def about():
    return {"message":"We are FastAPI Developers"}


@app.get("/view")
def view():
    data=load_data()
    return data

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str):
    data=load_data()
    if patient_id in data:
        return data[patient_id]
    else:
        return {"error":"Patient not found"}


