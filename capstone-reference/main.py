from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import datetime
from database import check_db_connection

app = FastAPI(title="Legacy Capstone API (Reference)")

# Tell FastAPI where our HTML files are
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    """Renders the full HTML homepage."""
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"title": "Home | Legacy Capstone Reference"},
    )


@app.get("/api/status", response_class=HTMLResponse)
def get_system_status():
    """Returns a partial HTML snippet for HTMX to inject."""
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    html_snippet = f"""
    <div class="border-l-4 border-green-500 pl-4">
        <strong class="text-green-700">System Online</strong><br>
        <span class="text-xs">Checked at: {current_time}</span>
    </div>
    """
    return HTMLResponse(content=html_snippet)


@app.get("/health")
def health_check():
    db_status = check_db_connection()
    return {"api": "healthy", "database": db_status}


@app.get("/roster", response_class=HTMLResponse)
def show_student_roster(request: Request):
    """Module 06 Capstone Feature: Renders a list of students."""
    # Mock data as requested in the tutorial
    mock_students = [
        {"name": "Alice Johnson", "major": "Computer Science"},
        {"name": "Bob Smith", "major": "Mathematics"},
        {"name": "Charlie Davis", "major": "Geospatial Sciences"},
    ]

    return templates.TemplateResponse(
        request=request,
        name="roster.html",
        context={
            "title": "Roster | Legacy Capstone Reference",
            "students": mock_students,
        },
    )
