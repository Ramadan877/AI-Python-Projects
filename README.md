# AI-Python-Projects

This repository contains three small Python projects demonstrating AI-related experiments and utilities. Each project is its own folder with a `main.py`, a `pyproject.toml`, and a `requirements.txt`.

Projects
-------

- `project1/` — A small demo project. Run using Python to explore the code in `project1/main.py`.
- `project2/` — A second example project. See `project2/main.py` for entrypoint and behavior.
- `project3/` — A third example project. Run `project3/main.py` to try it out.

Assumptions
-----------

1. Each project is runnable by invoking `python main.py` from its folder.
2. Each project contains a `requirements.txt` listing required packages.

Prerequisites
-------------

- Python 3.8+ installed.
- Git installed and configured (optional, required to push changes).

Quick start (Windows PowerShell)
--------------------------------

Open a PowerShell prompt and run these commands to create a virtual environment and install dependencies for each project.

```powershell
# from the repository root
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install per-project requirements (repeat for each project)
pip install -r project1\requirements.txt
pip install -r project2\requirements.txt
pip install -r project3\requirements.txt

# Run a project
python project1\main.py
# or
python project2\main.py
# or
python project3\main.py
```

Notes
-----

- If a `requirements.txt` is empty or missing, you can still run `main.py` if it has no external dependencies.
- If you prefer, create one virtual environment per project instead of a single shared `.venv`.

Contributing / Pushing changes
------------------------------

If you'd like to push changes to GitHub, make sure `origin` points to your repository and run:

```powershell
git add README.md
git commit -m "Add root README describing three projects"
git push -u origin main
```

Contact
-------

If you want this README expanded with per-project descriptions, screenshots, or usage examples, tell me which project(s) to document and I will update it.
