# Backend Task 2 - Flask Version

## Setup

1. Create virtual environment:
   python -m venv venv

2. Activate it:
   venv\Scripts\activate  (Windows)
   source venv/bin/activate (Mac/Linux)

3. Install dependencies:
   pip install -r requirements.txt

4. Run server:
   python run.py

Database: SQLite (auto-created)

## APIs

POST   /api/contact
POST   /api/inquiry
POST   /api/admin/register
POST   /api/admin/login
GET    /api/contact        (Admin JWT Required)
GET    /api/inquiry        (Admin JWT Required)
PUT    /api/inquiry/<id>   (Admin JWT Required)
DELETE /api/inquiry/<id>   (Admin JWT Required)