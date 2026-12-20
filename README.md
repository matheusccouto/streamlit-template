# streamlit-template

Minimal Python 3.15 template for [Streamlit](https://docs.streamlit.io/) apps deployed to Streamlit Community Cloud, powered by `uv`, `ruff`, `ty`, `pytest`, and GitHub Actions.

## Quickstart

```bash
uv sync
uv run streamlit run src/streamlit_template/app.py
```

## Checks

```bash
uv run ruff format --check
uv run ruff check
uv run ty check
uv run pytest
```

## Deploying to Streamlit Community Cloud

- Set **Main file path** to `src/streamlit_template/app.py` (or your renamed package path).
- Keep `uv.lock` committed — Community Cloud detects `uv.lock` and installs dependencies with `uv`.
- Add secrets in Community Cloud **App settings → Secrets** (never commit `.streamlit/secrets.toml`).

## Using This Template

After creating a repository from this template, replace `streamlit-template` / `streamlit_template` in:

1. `src/streamlit_template/` directory name
2. `pyproject.toml` (`project.name`, `project.description`)
3. `src/<your_pkg>/app.py`, `tests/test_app.py`, and `.agents/skills/preview-streamlit-app/SKILL.md`
4. `README.md`, `AGENTS.md`, `LICENSE`, and `uv.lock` (run `uv sync`)
