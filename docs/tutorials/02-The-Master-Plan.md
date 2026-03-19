# Module 02: The Master Plan (Documentation & AI)

Before we write a single line of backend or frontend code, we must understand the most critical component of the Legacy Tech Stack: **The `AGENTS.md` file and AI Collaboration.**

In this ecosystem, you are not coding alone. You are pair-programming with the **Legacy Mentor**, an AI system designed to enforce our exact standards, answer questions, and catch mistakes.

______________________________________________________________________

## 1. What is `AGENTS.md`?

The `AGENTS.md` file is the central nervous system of every project in our organization. It is a living document that lives in the root directory of your repository.

**It serves two purposes:**

1. **For You:** It is a quick-reference guide for the project's commands, architecture, and rules.
1. **For the AI:** It provides the exact context the AI needs to understand the project's boundaries. When you ask the AI a question, it reads `AGENTS.md` to ensure its answers comply with our tech stack rather than giving you generic (and often incorrect) internet advice.

### Structure of `AGENTS.md`

A standard `AGENTS.md` contains:

- **Project Identity:** Name and purpose.
- **Dos and Don'ts:** Strict rules for this specific project.
- **Commands:** The `just` commands needed to run the app.
- **Safety Rules:** Protocols before deploying or committing.
- **Project Map:** A breakdown of where files live.
- **Tech Stack & Resources:** Links to our official tools.

______________________________________________________________________

## 2. Using GitHub Copilot and Google Gemini

You will be using AI in two distinct ways:

### Inline Autocomplete (GitHub Copilot)

As you type in Antigravity or VSCode, Copilot will suggest lines of code. This is great for boilerplate, but **do not blindly accept suggestions.** Copilot does not know our strict "Legacy Standards" by default; it only knows what it sees in your current file.

### Chat Assistance (Gemini/Copilot Chat)

When you are stuck, need a concept explained, or are ready for a code review, you will use the AI Chat.

**The Golden Rule of AI Chat:** *Always provide context.*
Never just say "Fix this error." Instead, say: *"I am getting this error in `main.py`. I am using FastAPI and following the rules in `AGENTS.md`. How do I fix this?"*

______________________________________________________________________

## 3. The "Legacy Mentor" Prompt

To ensure the AI gives you advice that strictly adheres to our stack (and doesn't accidentally tell you to use React instead of HTMX, or `pip` instead of `uv`), we use a specific System Prompt called the **Legacy Mentor**.

Whenever you start a new chat session to discuss architectural decisions or get a full review of your code, you should prepend your request with the Legacy Mentor instructions or assure the AI is loaded with that persona.

*(Your supervisor will provide you with the exact text of the Legacy Mentor prompt or it will be pre-loaded into your enterprise AI workspace).*

### The Compliance Audit

The defining feature of this course and your future work is the **Compliance Audit**.

At the end of your modules, you will ask the Legacy Mentor to audit your work. You will provide it with your `AGENTS.md` and your code files. The Mentor will read them and generate a strict Compliance Report.

**If the Mentor flags an anomaly (e.g., you used an unauthorized library, or your formatting failed the `Ruff` check), you must fix it and resubmit.**

______________________________________________________________________

## Your First Task: Create the `AGENTS.md`

Let's initialize your first project.

1. Open your terminal (Ubuntu WSL2 if on Windows).
1. Create a new directory for your capstone project and navigate into it:

   ```bash
   mkdir legacy-capstone
   cd legacy-capstone
   ```

1. Create a new file named `AGENTS.md`:

   ```bash
   touch AGENTS.md
   ```

1. Open `AGENTS.md` in your IDE and paste the following baseline template. You will update this document as you progress through the modules.

```markdown
# AGENTS.md

## 1. Project Identity
**Name:** Legacy Capstone Project
**Purpose:** A student roster application to demonstrate mastery of the Global Tech Stack.

## 2. Global Tech Stack
- **Frontend:** Jinja2 + HTMX + Tailwind CSS
- **Backend:** Python 3.x + FastAPI
- **Database:** PostgreSQL with PostGIS
- **Tooling:** uv, specify (spec-kit), just, podman
- **Linting:** Ruff
- **Testing:** Pytest

## 3. Dos and Don'ts
- **DO:** Use `uv` for all dependency management.
- **DO NOT:** Use `pip` directly.
- **DO:** Format all code with Ruff before committing.
- **DO NOT:** Write heavy client-side JavaScript (use HTMX attributes instead).

## 4. Commands
We use two command layers:
- **Spec Layer (`spec-kit`)**: `/speckit.constitution`, `/speckit.specify`, `/speckit.plan`, `/speckit.tasks`, `/speckit.implement`
- **Execution Layer (`just`)**: *(to be populated in upcoming modules)*

## 5. Project Map
*(To be populated as directories are created)*
```

______________________________________________________________________

## The Audit

For this module, your audit is self-run. Check your `AGENTS.md` file. Does it contain the exact Tech Stack listed above? Are you inside the `legacy-capstone` directory?

If yes, you are ready for structured planning with spec-kit. Proceed to **Module 02.5: Spec-Driven Development with spec-kit**.
