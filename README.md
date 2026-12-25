# Student Management System

A mini project built with Python, SQLite, Pydantic, FastAPI and Streamlit.

## Features
- Add, view and delete students
- Marks validated between 0 and 100 with Pydantic
- Average marks shown in the Streamlit app

## Project structure
| File | Purpose |
|------|---------|
| `database.py` | SQLite queries |
| `models.py` | Pydantic models |
| `main.py` | FastAPI backend |
| `streamlit_app.py` | Streamlit frontend |

## How to run
Requires Python 3.10 or newer.

1. Clone the repository
   ```bash
   git clone https://github.com/YOUR_USERNAME/student-management-system.git
   cd student-management-system
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS/Linux
   ```
3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
4. Start the API
   ```bash
   uvicorn main:app --reload
   ```
   API docs: http://127.0.0.1:8000/docs
5. In a second terminal (with the virtual environment activated), start the app
   ```bash
   streamlit run streamlit_app.py
   ```
   App: http://localhost:8501

## API endpoints
| Method | Endpoint | Action |
|--------|----------|--------|
| POST | `/students` | Add a student |
| GET | `/students` | View all students |
| DELETE | `/students/{student_id}` | Delete a student |
