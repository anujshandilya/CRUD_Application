from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from utils.interact_with_db import load_json, edit_json

router = APIRouter()

db = 'data/jsondb.json'

@router.delete('/delete/{patient_id}')
def deletePatient(patient_id: str):
    data = load_json(db)

    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail='ID does not exists'
        )

    del data[patient_id]

    edit_json(db, data)

    return JSONResponse(
        status_code=201,
        content={'message':'Patient Info deleted'}
    )