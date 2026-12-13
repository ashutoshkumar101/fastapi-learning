from fastapi import FastAPI, Path, HTTPException, Query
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

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str= Path(..., description= 'id of the patient', example= 'P001')):
    # load the data
    data= load_data()

    # search in the data
    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(status_code=404, detail="Patient Not Found!")

@app.get("/sort")
def sorted(sort_by: str= Query(..., description= "field for sorting"), order: str= Query('asc', description= "order of sorting")):
    

    valid_fields= ['height', 'weight', 'bmi']
    
    # check the params validation
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail= "Not a valid Field!")
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code= 400, detail= "Not a valid order!")

    # load data
    data= load_data()

    sort_order= True if order== 'desc' else 'asc'

    sorted_data= sorted(data.values(), key= lambda x: x.get(sort_by, 0), reverse= sort_order)

    return sorted_data