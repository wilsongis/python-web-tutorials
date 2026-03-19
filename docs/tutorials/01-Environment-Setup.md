# Module 01: The Workshop Setup

Welcome to the **Legacy Tech Stack**. This stack has been carefully selected to prioritize speed, simplicity, and consistency. As a Junior Student Developer, your first objective is to set up your workshop exactly to the Global Standard.

Consistency is key. If you learn the stack here, you will be instantly comfortable on any project. We mandate a standardized Unix-like environment, which means **macOS (Apple Silicon)** or **Windows 11 using Windows Subsystem for Linux (WSL2)**. This ensures that every command you run behaves exactly the same way, regardless of your hardware.

______________________________________________________________________

## Prerequisites & Crash Courses

If you need a refresher on the basics, please review the following foundational topics before proceeding:

- [Python Basics](https://docs.python.org/3/tutorial/)
- [HTML/CSS Basics](https://developer.mozilla.org/en-US/docs/Learn/Getting_started_with_the_web)
- [Git & GitHub](https://docs.github.com/en/get-started/using-git/about-git)

______________________________________________________________________

## 1. The IDE: Google Antigravity or Visual Studio Code

We develop using Google Antigravity or Visual Studio Code.

- **Mac:** Download and install your preferred IDE.
- **Windows:** Download and install. Crucially, you must install the **WSL extension**. When developing, you will open your projects *inside* the WSL environment (Ubuntu), not in native Windows.

### GitHub Copilot

AI assistance is deeply integrated into our workflow.

- Ensure you have the **GitHub Copilot** extension installed and signed in.
- Familiarize yourself with the AI chat panel. You will need it to communicate with the Legacy Mentor and run your Compliance Audits!

______________________________________________________________________

## 2. Windows Users Only: Installing WSL2 (Ubuntu)

*If you are on a Mac, skip this step.*

1. Open **PowerShell** as Administrator.
1. Run: `wsl --install`
1. Restart your computer if prompted.
1. Open the "Ubuntu" app from your Start menu and set up your Linux username and password.
1. From now on, **all terminal commands in these tutorials must be run inside this Ubuntu terminal**, not PowerShell or Command Prompt. In your IDE, open a new WSL window and use the integrated terminal.

______________________________________________________________________

## 3. Tooling: `uv` (Package Management)

We use `uv` instead of `pip` or `conda`. Why? Because it is blazingly fast and deterministic, ensuring our dependencies resolve in milliseconds rather than minutes.

**Installation (Mac & WSL2):**

Open your terminal (the Ubuntu terminal for Windows users) and run:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

*(You may need to restart your terminal or open a new tab to ensure `uv` is in your PATH.)*

Verify the installation:

```bash
uv --version
```

______________________________________________________________________

## 4. Tooling: `spec-kit` / `specify` (Spec-Driven Development)

We use **spec-kit** to standardize how features are defined and implemented through structured artifacts (constitution, specification, plan, and tasks).

**Installation (Mac - Recommended):**

```bash
brew install specify
```

**Fallback Installation (Mac & WSL2 via `uv`):**

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
```

Verify the installation:

```bash
specify check
```

One-time usage (no persistent install):

```bash
uvx --from git+https://github.com/github/spec-kit.git specify check
```

______________________________________________________________________

## 5. Tooling: `just` (Command Runner)

We use `just` instead of raw bash scripts or `make`. It reads a `justfile` in our projects to run standard commands like `just run` or `just test`, abstracting away complex terminal arguments.

**Installation (Mac):**

```bash
brew install just
```

**Installation (WSL2 / Ubuntu):**

```bash
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/bin
export PATH="$PATH:$HOME/bin"
```

*(To make this permanent in WSL2, add `export PATH="$PATH:$HOME/bin"` to the bottom of your `~/.bashrc` file and restart your terminal.)*

Verify the installation:

```bash
just --version
```

______________________________________________________________________

## 6. Deployment: Podman (Containers)

We use Podman instead of Docker Desktop for local containerization. It is daemonless and rootless, providing a more secure and lightweight environment for running our PostgreSQL/PostGIS databases.

**Installation (Mac):**

```bash
brew install podman
podman machine init
podman machine start
```

**Installation (WSL2 / Ubuntu):**

```bash
sudo apt-get update
sudo apt-get -y install podman
```

Verify the installation:

```bash
podman --version
```

______________________________________________________________________

## The Audit

Before moving on to the next module, ensure your environment complies with the standard. Run these commands and verify they return version numbers without errors:

1. `uv --version`
1. `specify check`
1. `just --version`
1. `podman --version`

Once your workshop is ready, proceed to **Module 02: The Master Plan (Documentation & AI)**.
