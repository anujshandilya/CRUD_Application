# Patient Management System API

A RESTful **Patient Management System** built using **Python, FastAPI, Pydantic, and JSON-based storage**. This project provides APIs to create, retrieve, update, partially update, and delete patient records.

The application uses Pydantic models for request validation and automatically calculates patient BMI and age category.

## Features

- **Add Patient:** Register a new patient with personal and medical information.
- **View All Patients:** Retrieve details of all registered patients.
- **View Individual Patient:** Fetch patient information using a unique patient ID.
- **View Specific Details:** Retrieve a particular field of a patient's information.
- **Update Patient:** Replace all details of an existing patient.
- **Partially Update Patient:** Modify selected patient details without replacing the complete record.
- **Delete Patient:** Remove a patient record using their unique ID.
- **Data Validation:** Validate incoming data using Pydantic.
- **Automatic BMI Calculation:** Calculate BMI using patient height and weight.
- **Automatic Age Classification:** Categorize patients based on their age.
- **JSON Storage:** Store and manage patient records using a JSON file.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Pydantic | Data validation and modeling |
| Uvicorn | ASGI server |
| JSON | Data storage |

## Project Structure

```text
CRUD_Application/
│
├── app.py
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
├── requirements.txt
│
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/anujshandilya/CRUD_Application.git
```

### 2. Navigate to the project directory

```bash
cd CRUD_Application
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the application

```bash
uvicorn app:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

You can test all available endpoints directly through Swagger UI.

---

## API Endpoints

### 1. Home

**Method:** GET

```http
GET /
```

Returns a welcome message.

Example response:

```json
{
  "Message": "Patient Management System!"
}
```

### 2. Health Check

**Method:** GET

```http
GET /health
```

Checks whether the API is running.

Example response:

```json
{
  "Status": "OK"
}
```

### 3. View All Patients

**Method:** GET

```http
GET /view_all_patients
```

Returns all patient records stored in the JSON database.

### 4. View Patient by ID

**Method:** GET

```http
GET /view_patient/{id}
```

Example:

```http
GET /view_patient/P001
```

Returns the complete information of the specified patient.

If the patient ID does not exist, the API returns an error.

### 5. View Specific Patient Details

**Method:** GET

```http
GET /view_patient_specific_details?id=P001&detail=name
```

Parameters:

- `id`: Unique patient ID.
- `detail`: The specific field to retrieve.

Available fields include:

- name
- age
- height
- weight
- address
- bmi
- category
- issues

### 6. Add a New Patient

**Method:** POST

```http
POST /add_patient_info
```

Example request body:

```json
{
  "id": "P001",
  "name": "Rahul Sharma",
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
```

The API validates the incoming data and automatically calculates:

- BMI
- Age category

The patient ID must be unique.

### 7. Update Complete Patient Details

**Method:** PUT

```http
PUT /change_complete_details_of_Patient
```

This endpoint replaces the complete details of an existing patient.

Example request body:

```json
{
  "id": "P001",
  "name": "Rahul Sharma",
  "age": 26,
  "weight": 72,
  "height": 175,
  "issues": [
    "Fever"
  ],
  "address": {
    "city": "Hyderabad",
    "state": "Telangana",
    "pin": "500045",
    "country": "India"
  }
}
```

The patient ID must already exist.

### 8. Update Specific Patient Details

**Method:** PUT

```http
PUT /change_specific_details_of_Patient/{patient_id}
```

This endpoint allows you to update selected fields without replacing the entire patient record.

Example:

```http
PUT /change_specific_details_of_Patient/P001
```

Request body:

```json
{
  "age": 27,
  "weight": 75
}
```

Only the supplied fields are updated. Other existing fields remain unchanged.

### 9. Delete Patient

**Method:** DELETE

```http
DELETE /delete/{patient_id}
```

Example:

```http
DELETE /delete/P001
```

Deletes the specified patient record from the JSON database.

---

## Automatic Calculations

### BMI Calculation

The application automatically calculates Body Mass Index (BMI) using:

```text
BMI = Weight (kg) / Height (m)²
```

For example:

```text
Weight = 70 kg
Height = 175 cm

BMI = 70 / (1.75 × 1.75)

BMI = 22.86
```

### Age Classification

The application automatically assigns a category based on patient age.

| Age | Category |
|---|---|
| Below 10 | Child |
| 10–17 | Teen |
| 18–59 | Adult |
| 60 and above | Old |

These calculations are implemented using Pydantic computed fields.

## Data Storage

Patient information is stored in:

```text
data/jsondb.json
```

The application uses utility functions to:

- Load existing JSON records.
- Update patient information.
- Save modified records back to the JSON file.

The JSON file acts as the application's data store.

## Error Handling and Validation

The application handles several validation and data-related scenarios:

- Duplicate patient IDs.
- Invalid patient IDs.
- Missing patient records.
- Invalid patient parameters.
- Invalid patient age, height, and weight.
- Unsupported countries (currently restricted to India).

Pydantic validates the incoming request data before processing it.

## Future Improvements

Potential enhancements for the project include:

- Integration with MySQL or PostgreSQL.
- JWT-based authentication and authorization.
- Improved logging and exception handling.
- Pagination and filtering.
- Search patients by name or other attributes.
- Docker deployment.
- Automated unit and integration testing.

## Repository

GitHub: https://github.com/anujshandilya/CRUD_Application

---

**Author:** Anuj Shandilya

**Project:** Patient Management System API

**Framework:** FastAPI

**Language:** Python
