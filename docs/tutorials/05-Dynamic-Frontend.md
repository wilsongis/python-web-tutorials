# Module 05: The Dynamic Frontend

The Legacy Tech Stack rejects the complexity of heavy Single Page Applications (SPAs) like React or Angular for most use cases. Instead, we use a concept called **Hypermedia as the Engine of Application State (HATEOAS).**

This means our backend (FastAPI) will render HTML directly using **Jinja2** templates, and our frontend will become dynamic and interactive using HTML attributes provided by **HTMX**. For styling, we use utility classes from **Tailwind CSS**.

______________________________________________________________________

## 1. Installing Frontend Dependencies

First, we need to add the templating engine to our Python environment so FastAPI can render HTML.

Run the following in your terminal:

```bash
uv add jinja2 python-multipart
```

*(We add `python-multipart` because dealing with HTML forms requires it).*

______________________________________________________________________

## 2. Setting Up the Template Directory

By convention, FastAPI looks for HTML files in a directory called `templates`.

1. Create the `templates` directory:

```bash
mkdir templates
```

2. Inside that directory, create your layout file. A "layout" or "base" file contains the shell of your website (the `<head>`, the navigation bar, etc.) so you don't have to rewrite it for every page.

Create `templates/base.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title | default('Legacy App') }}</title>
    
    <!-- 1. Include Tailwind CSS for styling -->
    <script src="https://cdn.tailwindcss.com"></script>
    
    <!-- 2. Include HTMX for interactivity -->
    <script src="https://unpkg.com/htmx.org@1.9.10"></script>
    
    <!-- 3. Tailwind Configuration (Optional, for brand colors) -->
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        brand: '#1e40af',
                    }
                }
            }
        }
    </script>
</head>
<body class="bg-slate-50 text-slate-900 min-h-screen p-8">
    <div class="max-w-4xl mx-auto">
        <header class="mb-8 border-b pb-4">
            <h1 class="text-3xl font-bold text-brand">Legacy Capstone</h1>
        </header>
        
        <main>
            <!-- This is where individual pages will inject their content -->
            {% block content %}{% endblock %}
        </main>
    </div>
</body>
</html>
```

*Note: In production, we compile Tailwind CSS. For this tutorial, we are using the CDN script for simplicity.*

3. Now, create your homepage template at `templates/index.html`:

```html
{% extends "base.html" %}

{% block content %}
<div class="bg-white p-6 rounded-lg shadow-md">
    <h2 class="text-xl font-bold mb-4">Welcome, Junior Developer</h2>
    <p class="mb-4">This page was rendered by Jinja2 and styled with Tailwind CSS.</p>

    <!-- 4. The HTMX Magic -->
    <button 
        hx-get="/api/status" 
        hx-target="#status-result"
        class="bg-brand text-white px-4 py-2 rounded hover:bg-blue-900 transition-colors">
        Check System Status
    </button>
    
    <div id="status-result" class="mt-4 p-4 bg-slate-100 rounded text-sm text-slate-600">
        Status will appear here...
    </div>
</div>
{% endblock %}
```

### Understanding the HTMX Magic

Look closely at the `<button>` tag above:

- `hx-get="/api/status"`: When you click this button, HTMX sends a GET request to that URL.
- `hx-target="#status-result"`: HTMX takes whatever HTML the backend responds with and injects it directly into the `div` with that ID. **No JavaScript was written by you to achieve this!**

______________________________________________________________________

## 3. Wiring Jinja2 and HTMX to FastAPI

Now we must update `main.py` to tell FastAPI to use our templates and to respond to that HTMX button click.

Open `main.py` and completely overwrite it with this code:

```python
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import datetime

app = FastAPI(title="Legacy Capstone API")

# Tell FastAPI where our HTML files are
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    """Renders the full HTML homepage."""
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={"title": "Home | Legacy Capstone"}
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
```

**Notice the difference?**

- The `/` endpoint returns a *full* HTML page using Jinja2 templates.
- The `/api/status` endpoint returns a *partial snippet* of HTML. This is exactly what HTMX expects!

______________________________________________________________________

## 4. Test It Out

Start your server:

```bash
just run
```

Navigate to `http://127.0.0.1:8000`.

1. You should see a beautifully styled webpage (thanks to Tailwind).
1. Click the **"Check System Status"** button. The box below it should instantly update with a styled success message and timestamp, without the page refreshing (thanks to HTMX).

______________________________________________________________________

## 5. Update `AGENTS.md`

Update your project context so the AI understands your frontend architecture.

In `AGENTS.md`, update the **Project Map**:

```markdown
## 5. Project Map
- `main.py`: The FastAPI application and endpoints.
- `database.py`: Database connection and SQLAlchemy engine.
- `docker-compose.yml`: Podman infrastructure definition.
- `justfile`: Task runner commands.
- `templates/`: Directory containing Jinja2 HTML templates.
  - `base.html`: The master layout and script imports.
  - `index.html`: The homepage.
```

______________________________________________________________________

## The Audit

Open your AI Chat panel. Using the Legacy Mentor system prompt, paste your updated `AGENTS.md`, `main.py`, `templates/base.html`, and `templates/index.html`.

Tell the Mentor: *"Please perform a Compliance Audit on my Dynamic Frontend implementation."*

If the Mentor flags an anomaly regarding your use of HTMX attributes or Tailwind classes, fix the code and resubmit.

If you receive a clean report, you are ready for the final test!

Proceed to **Module 06: Capstone Compliance**.
