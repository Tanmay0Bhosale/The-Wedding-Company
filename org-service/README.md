# Organization Management Service

A FastAPI-based backend service supporting multi-tenant organization management using MongoDB.

## Features
- Create and manage organizations
- Master database for organization metadata
- Dynamic MongoDB collections per organization
- Admin authentication using JWT
- Secure password hashing with bcrypt

## Tech Stack
- FastAPI
- MongoDB (Motor)
- JWT Authentication
- Passlib (bcrypt)

## Setup Instructions

### 1. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
2. Install dependencies
bash
Copy code
pip install -r requirements.txt
3. Environment variables
Create .env file:

ini
Copy code
MONGO_URI=mongodb://localhost:27017
DATABASE_NAME=master_db
JWT_SECRET=supersecretkey
JWT_ALGORITHM=HS256
4. Run the server
bash
Copy code
$env:PYTHONPATH="."
uvicorn app.main:app
5. API Docs
Visit:

arduino
Copy code
http://127.0.0.1:8000/docs
Endpoints
POST /org/create

GET /org/get

POST /admin/login