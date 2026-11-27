from fastapi import APIRouter, HTTPException, Path, Query
from utils.interact_with_db import load_json

router = APIRouter()

db = 'data/jsondb.json'


@router.get('/')
def home():
    return {'Message':'Patient Management System!'}

@router.get('/health')
def health_check():
    return {'Status':'OK'}

@router.get('/view_all_patients')
def view_all_Patient_details():
    return load_json(db)

@router.get('/view_patient/{id}')
def view_patient(
    id: str = Path(
        ...,
        description='Patient ID',
        examples=['P001']
    )
):
    data = load_json(db)

    if id not in data:
        raise HTTPException(
            status_code=400,
            detail={
                'message':'Not a Valid ID!'
            }
        )

    return data[id]


@router.get('/view_patient_specific_details')
def view_specific_patient_data(
    id: str,
    detail: str
):
    data = load_json(db)
    
    if id not in data:
        raise HTTPException(
            status_code=400,
            detail={
                'message':'Not a Valid ID!'
            }
        )
    if detail not in data[id]:
        raise HTTPException(
            status_code=400,
            detail={
                'message':'Not a Valid Parameter',
                'Available Params': ['name', 'age', 'height', 'weight', 'address', 'bmi', 'category', 'issues']
            }
        )

    return data[id][detail]

