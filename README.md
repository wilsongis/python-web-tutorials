# Legacy Tech Stack - Student Onboarding

Welcome to the **Legacy Tech Stack**. This repository contains the official, step-by-step onboarding curriculum for Junior Student Developers.

By completing these tutorials, you will learn how to build, test, and deploy web applications that strictly adhere to our **Global Standard** for speed, consistency, and simplicity.

______________________________________________________________________

## 🎯 The Philosophy

The Legacy Tech Stack rejects unnecessary complexity. We do not use heavy Single Page Application (SPA) frameworks like React or Angular unless absolutely necessary. We prioritize:

- **Speed & Determinism:** Using the `uv` package manager.
- **Simplicity:** Server-rendered HTML (Jinja2) augmented with HTMX attributes for interactivity.
- **Isolation:** Running our data layer in containerized environments (Podman).
- **Automation:** Standardizing every project's workflow using `just`.

______________________________________________________________________

## 📚 Curriculum Overview

Please complete the modules in the following order. You maps your progress by building a fully-functional Capstone Project from scratch.

1. [**Module 01: The Workshop Setup**](docs/tutorials/01-Environment-Setup.md)\
   Configure your Apple Silicon or Windows 11 (WSL2) environment with `uv`, `just`, and `podman`.
1. [**Module 02: The Master Plan (Documentation & AI)**](docs/tutorials/02-The-Master-Plan.md)\
   Learn how to use `AGENTS.md` and collaborate with the "Legacy Mentor" AI for pair-programming and Compliance Audits.
1. [**Module 02.5: Spec-Driven Development with spec-kit**](docs/tutorials/02b-Spec-Driven-Development.md)\
   Initialize `specify`, produce constitution/spec/plan/tasks artifacts, and ground requirements in NotebookLM research context.
1. [**Module 03: The Backend Foundation**](docs/tutorials/03-Backend-Foundation.md)\
   Initialize a Python project, build a FastAPI web server, write Pytest tests, and enforce Ruff linting using a `justfile`.
1. [**Module 04: The Data Layer**](docs/tutorials/04-Data-Layer.md)\
   Spin up an isolated PostgreSQL & PostGIS database using Podman and connect it to your backend with SQLAlchemy.
1. [**Module 05: The Dynamic Frontend**](docs/tutorials/05-Dynamic-Frontend.md)\
   Serve HTML using Jinja2 templates, style with Tailwind CSS, and make the UI dynamic with HTMX attributes.
1. [**Module 06: Capstone Compliance**](docs/tutorials/06-Capstone-Compliance.md)\
   Build a "Student Roster" feature and submit your entire repository for the ultimate AI Compliance Audit.

______________________________________________________________________

## 🤖 The Legacy Mentor

Throughout this course, you will be audited by the **Legacy Mentor**, our standardized AI Persona designed to enforce codebase compliance.

*Note for Supervisors: Ensure students are provided with the Legacy Mentor Prompt to paste into their AI Chat windows before they run their audits at the end of Module 03, 04, 05, and 06.*

______________________________________________________________________

## ⚙️ Prerequisites

Before you begin **Module 01**, you must have:

- A macOS (Apple Silicon) or Windows 11 computer.
- Google Antigravity or Visual Studio Code installed.
- The GitHub Copilot extension installed and authenticated.
- A basic understanding of Python, HTML/CSS, and Git.

**[Click here to begin Module 01: The Workshop Setup](docs/tutorials/01-Environment-Setup.md)**

______________________________________________________________________

## 🛠️ Repository Maintenance (Supervisors)

This repository uses **MkDocs** and **Just** to maintain its own documentation. If you are a supervisor editing or reading these tutorials, you can run the following commands from the root directory:

- `just docs-serve`: Starts a live-reloading MkDocs server at `http://127.0.0.1:8000` to preview the tutorials.
- `just docs-build`: Compiles the tutorials into static HTML.
- `just lint`: Runs Ruff formatting to ensure any python scripts in the reference solution remain compliant.
