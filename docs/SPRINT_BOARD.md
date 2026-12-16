# Sprint 1 Board (Agile Practice Backlog)

In a real Accenture Data & AI project, work is tracked as **User Stories** with **Acceptance Criteria**. Work through these tickets one by one in order.

---

## TICKET-1: Local Dev Environment & Baseline Verification (Status: Ready to Verify)
**As a** consultant joining the project,  
**I want** to open the repo in VS Code, activate `.venv`, and run the existing API and tests locally,  
**So that** I know my development environment works before changing any code.

**Acceptance Criteria:**
- [x] Folder opened in VS Code (`File -> Open Folder -> sales-insights-service`).
- [ ] VS Code Python interpreter set to `.venv`.
- [ ] `pytest -v` passes all 3 baseline tests.
- [ ] `uvicorn src.main:app --reload` runs locally and `http://127.0.0.1:8000/summary` returns JSON.

---

## TICKET-2: Add `revenue_by_region` Feature via Git Feature Branch (Status: To Do)
**As a** business stakeholder,  
**I want** `/summary` to include revenue broken down by region (`APAC`, `EMEA`, `AMER`),  
**So that** I can compare regional performance without manual Excel pivot tables.

**Acceptance Criteria:**
- [ ] Create a new Git branch: `git checkout -b feat/revenue-by-region`.
- [ ] Update `summarize_sales()` in `src/analyzer.py` to return `"revenue_by_region": {...}` (rounded to 2 decimal places).
- [ ] Add a test assertion in `tests/test_analyzer.py` verifying `revenue_by_region`.
- [ ] `ruff check .` and `pytest -v` pass with zero errors.
- [ ] Commit changes cleanly on the feature branch.

---

## TICKET-3: Containerize the Service with Docker (Status: To Do)
**As a** delivery engineer,  
**I want** to package the Python API into a Docker container and test it locally,  
**So that** it behaves identically on my laptop and in Google Cloud.

**Acceptance Criteria:**
- [ ] Docker Desktop installed and running.
- [ ] `docker build -t sales-insights-service:v1 .` succeeds.
- [ ] `docker run -p 8080:8080 sales-insights-service:v1` serves `/health` and `/summary` at `http://localhost:8080/summary`.

---

## TICKET-4: Push to GitHub & Trigger CI Pipeline (Status: To Do)
**As a** tech lead,  
**I want** automated linting, tests, and Docker build checks to run on every Pull Request,  
**So that** broken code cannot be merged into `main`.

**Acceptance Criteria:**
- [ ] Project pushed to a GitHub repository (`main` + `feat/revenue-by-region`).
- [ ] Open a Pull Request from `feat/revenue-by-region` -> `main`.
- [ ] Confirm `.github/workflows/ci.yml` passes both `Lint & Unit Tests` and `Verify Docker Image Builds`.

---

## TICKET-5: Deploy Container to GCP Cloud Run (Status: To Do)
**As a** client delivery team,  
**I want** the containerized API running live on Google Cloud Run,  
**So that** stakeholders can access a managed HTTPS endpoint.

**Acceptance Criteria:**
- [ ] Authenticated with `gcloud auth login` and active GCP project selected.
- [ ] Deployed via `gcloud run deploy sales-insights-service --source . --region australia-southeast1 --allow-unauthenticated` (or via Artifact Registry).
- [ ] Live Cloud Run URL returns valid JSON from `/health` and `/summary`.
