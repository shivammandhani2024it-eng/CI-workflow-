# CI Workflow Practical (GitHub Actions + Python)

This project demonstrates a Continuous Integration (CI) workflow using **GitHub Actions** and **pytest** on a simple Python calculator application.

## Project Files
- `calculator.py` — Simple calculator functions (`add`, `subtract`, `multiply`, `divide`)
- `test_calculator.py` — Automated unit tests using `pytest`
- `requirements.txt` — Python dependencies (`pytest`)
- `.github/workflows/ci.yml` — GitHub Actions workflow that runs tests automatically on push or pull request to `main`
- `.gitignore` — Excludes virtual environments and Python/pytest cache files

## Run Locally
```bash
pip install -r requirements.txt
python calculator.py
pytest -v
```

## CI Verification
Automatic CI trigger verified on push to `main`.

