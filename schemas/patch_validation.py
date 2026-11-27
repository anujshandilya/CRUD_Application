from pydantic import BaseModel, field_validator, Field, computed_field
from typing import List, Annotated, Optional

class Address_Details(BaseModel):
    city: Annotated[
        Optional[str],
        Field(
            default=None,
            description='City from where the patient belongs'
        )
    ]
    state: Annotated[
        Optional[str],
        Field(
            default=None,
            description='State from where the patient belongs'
        )
    ]
    pin: Annotated[
        Optional[str],
        Field(
            default=None,
            description='Pincode from where the patient belongs'
        )
    ]
    country: Annotated[
        Optional[str],
        Field(
            default=None,
            description='Country from where the patient belongs'
        )
    ]

    @field_validator('country')
    @classmethod
    def validate_country(cls, value: str):
        value = value.strip().title()

        if value != 'India':
            raise ValueError(f"Not available for {value}")

        return value




class Patient_Data(BaseModel):

    name: Annotated[
        Optional[str], Field(
            default=None,
            max_length=50,
            description='Name of the Patient'
        )
    ]
    age: Annotated[
        Optional[int], Field(
            default=None,
            description='Age of the Patient',
            gt=0
        )
    ]
    weight: Annotated[
        Optional[float], Field(
            default=None,
            description='Weight of the Patient in Kgs',
            gt=0
        )
    ]
    height: Annotated[
        Optional[float], Field(
            default=None,
            description='Height of the Patient in cm',
            gt=0
        )
    ]
    issues: Annotated[
        Optional[List[str]], Field(
            default=None,
            description='All the issues that the Patient have',
        )
    ]
    address: Address_Details = None

if __name__ == '__main__':
    #Just to Test this....

    address = {
        'city':'Hyderabad',
        'country':'India'
    }

    validated_address = Address_Details(**address)
    print('Address part validated Successfully')


    detail = {
        'name':'a',
        'age':25,

        'address':validated_address,
        'issues':['a','b','c','d']
    }

    validated_patient_data = Patient_Data(**detail)
    print('Patient part validated Successfully')


