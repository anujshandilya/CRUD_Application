from pydantic import BaseModel, field_validator, Field, computed_field
from typing import List, Annotated

class Address_Details(BaseModel):
    city: Annotated[
        str,
        Field(
            ...,
            description='City from where the patient belongs'
        )
    ]
    state: Annotated[
        str,
        Field(
            ...,
            description='State from where the patient belongs'
        )
    ]
    pin: Annotated[
        str,
        Field(
            ...,
            description='Pincode from where the patient belongs'
        )
    ]
    country: Annotated[
        str,
        Field(
            ...,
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
    id: Annotated[
        str, Field(
            ...,
            description='Patient_ID',
            examples=['P001']
        )
    ]
    name: Annotated[
        str, Field(
            ...,
            max_length=50,
            description='Name of the Patient'
        )
    ]
    age: Annotated[
        int, Field(
            ...,
            description='Age of the Patient',
            gt=0
        )
    ]
    weight: Annotated[
        float, Field(
            ...,
            description='Weight of the Patient in Kgs',
            gt=0
        )
    ]
    height: Annotated[
        float, Field(
            ...,
            description='Height of the Patient in cm',
            gt=0
        )
    ]
    issues: Annotated[
        List[str], Field(
            ...,
            description='All the issues that the Patient have',
        )
    ]
    address: Address_Details

    @computed_field
    @property
    def bmi(self) -> float:
        return (self.weight/(((self.height)/100)**2))

    @computed_field
    @property
    def category(self) -> str:
        if self.age < 10:
            return "Child"
        elif self.age < 18:
            return "Teen"
        elif self.age < 60:
            return "adult"
        else:
            return "old"

if __name__ == '__main__':
    #Just to Test this....

    address = {
        'city':'Hyderabad',
        'state':'Telangana',
        'pin':'500045',
        'country':'India'
    }

    validated_address = Address_Details(**address)
    print('Address part validated Successfully')


    detail = {
        'name':'a',
        'age':25,
        'weight':60,
        'height':177,
        'address':validated_address,
        'issues':['a','b','c','d']
    }

    validated_patient_data = Patient_Data(**detail)
    print('Patient part validated Successfully')
    print(validated_patient_data.bmi)
    print(validated_patient_data.category)

