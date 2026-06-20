# LeaveFlow

LeaveFlow is a simple Employee Leave Management System built using FastAPI, Streamlit, SQLite, and SQLAlchemy.

## Features

- Create Employees
- Apply for Leave
- View Leave History
- Manager Approval Workflow
- Leave Rejection Workflow
- Dashboard Statistics
- Status Tracking (Approved, Pending, Rejected)

## Tech Stack

- Python
- FastAPI
- Streamlit
- SQLite
- SQLAlchemy

## Project Structure

```text
myapp/
│
├── backend/
│   ├── main.py
│   ├── crud.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Installation

### Clone Repository

```bash
git clone <your-repository-url>
cd myapp
```

### Create Virtual Environment

```bash
python -m venv myvenv
source myvenv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Backend

```bash
cd backend
uvicorn main:app --reload
```

### Run Frontend

```bash
cd frontend
streamlit run app.py
```

## Author

Aswin