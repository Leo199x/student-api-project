# Student API Project

This project implements a simple student management API using AWS services: Lambda, API Gateway, DynamoDB, and S3. It includes HTML forms for uploading and querying student data.

## Architecture

- **Lambda Functions**
  - `create_student`: Handles POST requests to store student details and upload photos to S3.
  - `get_student`: Handles GET requests to fetch student details and return the photo in Base64.

- **API Gateway**
  - Stage: `deve`
  - Routes:
    - `POST /students` → `create_student`
    - `GET /students/{id}` → `get_student`
    - `OPTIONS /students` and `OPTIONS /students/{id}` → CORS preflight

- **DynamoDB**
  - Table stores student information: `StudentID` (primary key), `Name`, `Address`, `Email`, `Phone`, `PhotoFilename`.

- **S3 Bucket**
  - Stores student photos (`.jpg`) referenced in DynamoDB.

## Setup

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd student-api-project
2. Serve HTML locally for testing:

python -m http.server 8000


3. Open in browser:

Upload form: http://localhost:8000/upload_student.html

Query form: http://localhost:8000/query_student.html

Lambda Deployment

1. Package your Lambda code:

zip lambda_create_student.zip lambda_create_student.py
zip lambda_get_student.zip lambda_get_student.py


2. Update Lambda functions via AWS CLI:

aws lambda update-function-code --function-name create_student --zip-file fileb://lambda_create_student.zip
aws lambda update-function-code --function-name get_student --zip-file fileb://lambda_get_student.zip


3. Deploy API Gateway stage (deve) after Lambda updates.