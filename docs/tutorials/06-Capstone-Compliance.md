# Module 06: Capstone Compliance

You now have a complete, working architecture built exactly to the Global Standard. You have a fast dependency manager (`uv`), a standardized task runner (`just`), a strict linter (`ruff`), an isolated spatial database (`podman` + PostgreSQL/PostGIS), a robust backend (`FastAPI`), and a dynamic frontend (`Jinja2` + `HTMX` + `Tailwind`).

Your final task is to build a feature, document it, and pass the ultimate Compliance Audit.

______________________________________________________________________

## 1. The Capstone Feature: A Student Roster

Your goal is to build a simple page that displays a list of students.

### Requirements

1. **The Route:** Create a new GET endpoint in `main.py` called `/roster` that returns a full HTML page.
1. **The Template:** Create `templates/roster.html` (which should extend `base.html`).
1. **The Data:** For now, you do not need to query PostgreSQL. You can hardcode a Python list of dictionaries representing students (e.g., `[{"name": "Alice", "major": "Computer Science"}, {"name": "Bob", "major": "Mathematics"}]`).
1. **The UI:** Pass the mock data to your Jinja2 template and use a `{% for student in students %}` loop to render them as a Tailwind-styled list or table.
1. **The Quality Check:** Before running the app, you MUST run `just check` to ensure your code is formatted by Ruff and that your existing tests still pass.

*Hint: If you get stuck, use the AI Chat. Tell the AI:*
*"I am building a new endpoint in FastAPI that uses Jinja2 templates and Tailwind CSS. How do I pass a list of students to my template and render it in a table?"*

______________________________________________________________________

## 2. Finalizing `AGENTS.md`

Your `AGENTS.md` is the source of truth for your project. Before your final audit, it must be perfect.

Review your `AGENTS.md` and ensure it has every section required by the Global Standard:

1. **Project Identity**
1. **Global Tech Stack**
1. **Dos and Don'ts**
1. **Commands** (Must include all your `just` commands)
1. **Project Map** (Must include your new `roster.html`)

Add a final section to the bottom:

```markdown
## 6. Resources
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [HTMX Documentation](https://htmx.org/docs/)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Just Command Runner](https://just.systems/man/en/)
- [uv Package Manager](https://github.com/astral-sh/uv)
- [spec-kit](https://github.com/github/spec-kit)
```

Before final audit, ensure your `AGENTS.md` also documents your spec-driven workflow commands (`/speckit.constitution`, `/speckit.specify`, `/speckit.plan`, `/speckit.tasks`, `/speckit.implement`) and where spec artifacts are stored.

______________________________________________________________________

## 3. The Ultimate Compliance Audit

This is it. You will now submit your entire project to the Legacy Mentor.

1. Open your AI Chat panel.
1. Ensure the AI is primed with the **Legacy Mentor** system instruction.
1. Paste the contents of:
   - `AGENTS.md`
   - Your spec-kit artifacts (constitution, spec, plan, tasks)
   - Your NotebookLM research summary used to drive `/speckit.specify`
   - `pyproject.toml`
   - `justfile`
   - `docker-compose.yml`
   - `main.py`
   - `database.py`
   - `templates/base.html`
   - `templates/index.html`
   - `templates/roster.html`

Tell the Mentor: **"Please perform a final Compliance Audit on my Capstone Project."**

### Grading

- **Pass:** The Mentor returns a "Compliance Report" stating that your project fully aligns with the Global Tech Stack and flags zero non-standard tools.
- **Fail:** The Mentor spots a deviation (e.g., you wrote inline JavaScript instead of using HTMX, you used `pip` instead of `uv`, your `AGENTS.md` is missing a section, or your implementation is not backed by compliant spec-kit planning artifacts).

If you fail, read the Mentor's Note, fix the anomaly, and run the audit again.

### Conclusion

If you have passed the Capstone Audit, **congratulations!**

You now understand the expectations, tooling, and workflow of our development team. Because you have learned this standard, you can now check out *any* project in our portfolio, read its `AGENTS.md`, and immediately know how to run the app, test the code, and contribute features.

Welcome to the team!
