from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse

from schemas.patch_validation import Patient_Data

from utils.interact_with_db import load_json, edit_json


router = APIRouter()
db = 'data/jsondb.json'


@router.put('/change_specific_details_of_Patient/{patient_id}')
def change_complete_details_of_Patient(patient_id: str, data: Patient_Data):
    db_data = load_json(db)

    if patient_id not in db_data:
        raise HTTPException(
            status_code=400,
            detail={
                'message':'ID doesnot exists!'
            }
        )
    
    new_details = data.model_dump(exclude_unset=True)

    for k,v in new_details.items():
        db_data[patient_id][k] = v
     
    edit_json(file_location=db, edited_json=db_data)

    return JSONResponse(
        status_code=201,
        content={
            'message':'Patient Data Edited!'
        }
    )