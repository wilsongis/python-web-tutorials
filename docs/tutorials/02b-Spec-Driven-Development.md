# Module 02.5: Spec-Driven Development with spec-kit

You now have your AI context baseline from `AGENTS.md`. Before writing backend and frontend code, we add a formal planning workflow using **spec-kit**.

This module teaches you how to create auditable implementation artifacts before coding:

- **Constitution:** project principles and guardrails
- **Specification:** user requirements and behavior
- **Plan:** technical architecture and constraints
- **Tasks:** actionable implementation checklist

______________________________________________________________________

## 1. Why spec-kit in this stack?

The Legacy Tech Stack already standardizes execution (`just`), dependency management (`uv`), testing (`pytest`), and linting (`ruff`).

`spec-kit` standardizes the **upstream planning layer** so teams are aligned on *what* to build before generating code.

- `just` = run and verify work
- `spec-kit` = define and structure work

______________________________________________________________________

## 2. Artifact-First Workflow

After `specify init`, you will have slash commands available in your AI assistant (`/speckit.*`).

Core workflow:

1. `/speckit.constitution` — define project principles and quality rules.
1. `/speckit.specify` — define requirements and user outcomes.
1. `/speckit.plan` — define architecture and stack constraints.
1. `/speckit.tasks` — convert plan to executable tasks.
1. `/speckit.implement` — execute tasks in a structured way.

Optional quality commands:

- `/speckit.clarify` (recommended before planning)
- `/speckit.analyze` (recommended after tasks, before implement)
- `/speckit.checklist` (custom quality checks)

______________________________________________________________________

## 3. Initialize spec-kit in your existing capstone repository

Ensure you are in your `legacy-capstone` directory.

For GitHub Copilot users in this curriculum:

```bash
specify init --here --ai copilot
```

If you need one-time execution without persistent installation:

```bash
uvx --from git+https://github.com/github/spec-kit.git specify init --here --ai copilot
```

Validate your environment:

```bash
specify check
```

______________________________________________________________________

## 4. NotebookLM Research Context (Required)

Before running `/speckit.specify`, gather foundational context from NotebookLM (or equivalent approved research workflow).

Create a short research brief in your project notes including:

- Problem statement and user goals
- Constraints (tech stack, compliance, deployment assumptions)
- Key references and assumptions
- Non-goals and boundaries

Then feed that context into `/speckit.specify` so generated artifacts reflect real requirements instead of generic prompts.

______________________________________________________________________

## 5. Artifact Expectations for Compliance

By the end of this module, you should be able to show:

- A constitution aligned to your project standards
- A feature specification tied to user outcomes
- A technical plan aligned to FastAPI + Jinja2 + HTMX + Tailwind + PostgreSQL/PostGIS
- A task list that maps plan items to implementable steps

These artifacts become part of your final capstone audit package.

______________________________________________________________________

## 6. Practical Exercise

Use your capstone “Student Roster” direction and run:

1. `/speckit.constitution` with quality and testing principles
1. `/speckit.specify` for roster behavior and user outcomes
1. `/speckit.plan` with Legacy stack constraints
1. `/speckit.tasks`

Only after this, continue to implementation modules.

______________________________________________________________________

## The Audit

Open AI Chat with the Legacy Mentor persona and provide:

- `AGENTS.md`
- Your generated spec-kit artifacts
- A short NotebookLM research summary

Ask: *"Please perform a Compliance Audit on my spec-driven planning artifacts before implementation."*

If artifacts are underspecified, revise them before proceeding.

Proceed to **Module 03: The Backend Foundation**.
