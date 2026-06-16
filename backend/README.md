# FastAPI Backend

This is a basic FastAPI backend project.

## Setup

1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   ./venv/Scripts/activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the application

To run the application, use the following command:
```bash
uvicorn main:app --reload
```

The health check endpoint will be available at `http://127.0.0.1:8000/health`.