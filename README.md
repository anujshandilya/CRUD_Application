Patient Management System – CRUD Application

A RESTful API built using Python, FastAPI, and Pydantic to manage patient information. This application demonstrates CRUD (Create, Read, Update, Delete) operations using a JSON file as a lightweight database.

🚀 Features
Create: Add new patient records with validated information.
Read: Retrieve all patient records or details of a specific patient.
Read Specific Fields: Fetch individual details of a patient using their ID and field name.
Update (PUT): Replace the complete details of an existing patient.
Partial Update (PATCH): Modify selected fields without changing the remaining information.
Delete: Remove a patient record using their unique ID.
Data Validation: Validate patient information using Pydantic models.
Automatic BMI Calculation: Calculate BMI using the patient's height and weight.
Patient Categorization: Automatically categorize patients based on their age.
JSON Storage: Store and manage patient records in a local JSON file.
Health Check: Check whether the API is running.
🛠️ Technologies Used
Python – Backend programming language.
FastAPI – Web framework for building REST APIs.
Pydantic – Data validation and schema management.
Uvicorn – ASGI server.
JSON – Lightweight data storage.
📁 Project Structure
text
CRUD_Application/
│
├── data/
│   └── jsondb.json
│
├── routes/
│   ├── gett.py
│   ├── postt.py
│   ├── putt.py
│   ├── patchh.py
│   └── delt.py
│
├── schemas/
│   ├── post_validation.py
│   └── patch_validation.py
│
├── utils/
│   └── interact_with_db.py
│
├── app.py
├── requirements.txt
└── README.md

⚙️ Installation and Setup
1. Clone the repository
bash
git clone https://github.com/anujshandilya/CRUD_Application.git

2. Navigate to the project directory
bash
cd CRUD_Application

3. Create a virtual environment
bash
python -m venv venv

4. Activate the virtual environment

Windows:

bash
venv\Scripts\activate


Linux / macOS:

bash
source venv/bin/activate

5. Install dependencies
bash
pip install -r requirements.txt

6. Run the application
bash
python app.py


Alternatively, run the application using Uvicorn:

bash
uvicorn app:app --reload


The application will be available at:

text
http://127.0.0.1:8000

📖 API Documentation

FastAPI automatically generates interactive API documentation.

Once the application is running, visit:

Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc

You can use these interfaces to explore and test the API endpoints.

🔗 API Endpoints
HTTP Method	Endpoint	Description
GET	/	Welcome message
GET	/health	API health check
GET	/view_all_patients	Retrieve all patients
GET	/view_patient/{id}	Retrieve a patient by ID
GET	/view_patient_specific_details?id={id}&detail={detail}	Retrieve a specific patient field
POST	/add_patient_info	Add a new patient
PUT	/change_complete_details_of_Patient	Update complete patient details
PUT	/change_specific_details_of_Patient/{patient_id}	Partially update patient details
DELETE	/delete/{patient_id}	Delete a patient
📝 Request Examples
1. Add a New Patient (POST)

Endpoint:

http
POST /add_patient_info


Request Body:

json
{
    "id": "P001",
    "name": "John Doe",
    "age": 25,
    "weight": 70,
    "height": 175,
    "issues": [
        "Headache",
        "Fever"
    ],
    "address": {
        "city": "Hyderabad",
        "state": "Telangana",
        "pin": "500045",
        "country": "India"
    }
}


Response:

json
{
    "message": "Patient Added!"
}

2. Retrieve All Patients (GET)

Endpoint:

http
GET /view_all_patients


Returns all patient records stored in the JSON database.

3. Retrieve a Specific Patient (GET)

Endpoint:

http
GET /view_patient/P001


Returns the complete information of the patient with ID P001.

4. Retrieve Specific Patient Details (GET)

Endpoint:

http
GET /view_patient_specific_details?id=P001&detail=name


Returns only the requested field of the patient.

Supported fields include:

name
age
height
weight
address
bmi
category
issues
5. Update Complete Patient Information (PUT)

Endpoint:

http
PUT /change_complete_details_of_Patient


Request Body:

Send the complete patient information, including the existing patient ID, to replace the previous record.

6. Update Specific Patient Information (PATCH)

Endpoint:

http
PUT /change_specific_details_of_Patient/P001


Request Body:

json
{
    "age": 26,
    "weight": 72
}


Only the supplied fields are updated. Other existing patient information remains unchanged.

7. Delete a Patient (DELETE)

Endpoint:

http
DELETE /delete/P001


Deletes the patient record associated with the provided ID.

🧮 Automatic Calculations
Body Mass Index (BMI)

The application automatically calculates BMI using the following formula:

text
BMI = Weight (kg) / Height (m)²


For example:

text
Weight = 70 kg
Height = 175 cm

BMI = 70 / (1.75 × 1.75)
BMI = 22.86

Patient Categorization

Patients are automatically categorized based on their age:

Age	Category
Below 10	Child
10–17	Teen
18–59	Adult
60 and above	Old
✅ Data Validation

Pydantic models are used to validate incoming patient information.

Some validation rules include:

Patient ID must be provided.
Patient name cannot exceed 50 characters.
Age must be greater than zero.
Weight must be greater than zero.
Height must be greater than zero.
Address information must be provided when creating a patient.
Country is restricted to India.

Invalid input is rejected through FastAPI's validation mechanism.

💾 Database

This project uses a local JSON file instead of a traditional relational database.

Database location:

text
data/jsondb.json


The application reads and writes patient records using utility functions defined in:

text
utils/interact_with_db.py


This approach keeps the project lightweight and easy to understand.

🎯 Learning Objectives

This project demonstrates practical implementation of:

RESTful API development using FastAPI.
CRUD operations.
HTTP methods and API endpoints.
Pydantic data validation.
Request body and query parameter handling.
PUT vs. partial update behavior.
JSON file handling in Python.
Automatic field calculations using Pydantic.
Modular application architecture using FastAPI routers.
🔮 Future Improvements
Integrate a database such as PostgreSQL or MongoDB.
Implement authentication and authorization.
Add pagination and filtering.
Improve error handling and response consistency.
Add automated unit and integration tests.
Introduce logging and monitoring.
👨‍💻 Author

Anuj Shandilya

GitHub: @anujshandilya

📄 License

No license has currently been specified for this repository. Please contact the repository owner regarding permissions for reuse and distribution.
