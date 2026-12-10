from fastapi import FastAPI
import json

app= FastAPI()

def load_data():
    # open the file
    with open('patients.json', 'r') as f:
        # load the data
        data= json.load(f)

    # return the data
    return data

@app.get("/")
def hello():
    return {'message': 'Patient Management System API'}

@app.get("/about")
def about():
    return {'message': "A fully fuctional API to manage the patients data"}

@app.get("/view")
def view():
    data= load_data()

    return data