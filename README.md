# Job Agent

An autonomous, multi-agent job search, ATS-friendly CV tailoring, and browser-based application pipeline with strict privacy boundaries and human-in-the-loop safeguards.

---

## Architecture

`job-agent` separates **agent orchestration rules**, **deterministic document compilation**, and **private candidate state** so that the workflow can operate reliably across job boards while keeping all personal data local and out of version control.

```text
+-------------------------------------------------------------------+
|                     1. Context & State Loader                     |
|   profile.md (tracks & skills)  |  constraints.md (filters)       |
|   applied_log.md (deduplication ledger)                           |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|               2. Discovery & Qualification Agent                  |
|   - Queries allowlisted remote job boards (rate-limited)          |
|   - Deduplicates against applied_log.md                           |
|   - Filters by schedule fit, contract type, and anti-scam rules   |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|             3. CV Tailoring & PDF Rendering Pipeline              |
|   templates/cv_template.md + job posting -> ready/<slug>/cv_draft |
|   build_cv.py: Markdown -> HTML -> templates/cv_style.css -> PDF  |
|   Generates interview_prep.md when [NEEDS PREP] skills are used   |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|              4. Browser Application & Safety Gate                 |
|   - Standard forms: submits application -> moves to archive/      |
|   - External ATS / CAPTCHA / custom questions -> needs_manual     |
|   - Updates applied_log.md (READY -> SUBMITTED / needs_manual /   |
|     SKIPPED)                                                      |
+-------------------------------------------------------------------+
```

### Core Components

| File / Path | Role |
| :--- | :--- |
| `AGENT_INSTRUCTIONS.md` | Orchestration prompt defining batch size (up to 5 roles/run), track priority, CV formatting constraints, submission rules, and post-run cleanup. |
| `constraints.md` | Hard operational boundaries: availability windows, allowed/blocked platforms, employer blacklists, and scam/mismatch exclusions. |
| `build_cv.py` | Deterministic CLI compiler that converts tailored Markdown drafts into styled A4 PDFs via `markdown` and `weasyprint`. |
| `templates/cv_template.md` | Single-column, F-pattern ATS-friendly Markdown resume blueprint with clean placeholder tokens. |
| `templates/cv_style.css` | Print-first A4 stylesheet controlling typography, hierarchy, spacing, and EU GDPR footer layout. |
| `profile.example.md` | Multi-track candidate profile template (`Track A`: IT Support, `Track B`: Dev/Data/QA, `Track C`: Remote Ops/Support) separating `[READY]` and `[NEEDS PREP]` skills. |
| `applied_log.example.md` | State ledger template illustrating the `READY` -> `SUBMITTED` / `needs_manual` / `SKIPPED` lifecycle. |

---

## Safeguards & Reliability

Automating job discovery and application staging introduces real operational risks (duplicate submissions, bot-detection loops, hallucinated links, and broken ATS redirects). The pipeline enforces five explicit safeguards:

1. **Deduplication via State Logs (`applied_log.md`):**
   Every evaluated vacancy is recorded with its canonical URL, company, role, track, and status. Before staging or submitting an application, the agent checks `applied_log.md` to eliminate duplicate outreach across sessions.
2. **Human-in-the-Loop Fallback (`needs_manual` / `READY_FOR_REVIEW`):**
   Whenever a workflow encounters a CAPTCHA, login wall, ambiguous shift schedule, custom screening/legal question, or an external ATS redirect (Lever, Greenhouse, Workday, eRecruiter), the agent stops, preserves the compiled PDF and prep notes under `ready/<company_slug>/`, and marks the entry `needs_manual` for manual review.
3. **Rate-Limiting & Anti-Loop Protection:**
   Browser navigation uses paced human-like delays between actions, blocks known WAF-heavy domains in `constraints.md`, and enforces a strict 2-attempt failure ceiling (`SKIPPED_ERROR`) to prevent infinite retry loops.
4. **Empty-Link Validation:**
   `constraints.md` enforces a strict **No Empty Profile Links** guard: unpopulated GitHub or portfolio URLs are omitted from CVs, cover messages, and form fields. If a posting marks a portfolio URL as mandatory, the agent halts submission and flags `needs_manual`.
5. **Privacy-First Git Isolation:**
   `.gitignore` blocks `profile.md`, `applied_log.md`, `ready/`, `archive/`, `*.pdf`, `.env`, and browser session/cookie storage so personal contact details and generated resumes never enter version control.

---

## Setup & Usage

### 1. Prerequisites

- **Python 3.10+**
- **WeasyPrint system dependencies** (Pango, Cairo, GDK-PixBuf). On Debian/Ubuntu:
  ```bash
  sudo apt-get update && sudo apt-get install -y libpango-1.0-0 libpangoft2-1.0-0 libcairo2 libgdk-pixbuf-2.0-0
  ```

### 2. Clone & Install Dependencies

```bash
git clone https://github.com/<your-username>/job-agent.git
cd job-agent

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Private Workspace Files

Create your local (git-ignored) configuration files from the provided examples:

```bash
cp profile.example.md profile.md
cp applied_log.example.md applied_log.md
```

Then edit:
- `profile.md` — add your real contact details, languages, education, tracks, and projects.
- `constraints.md` — replace `{{UNAVAILABLE_HOURS}}`, `{{TIMEZONE}}`, `{{ALLOWED_REGIONS}}`, and platform lists with your own availability and target boards.
- `templates/cv_template.md` — optionally customize layout headings or GDPR footer text while keeping your personal data sourced from `profile.md`.

### 4. Generate a Tailored PDF CV

Compile any tailored Markdown draft into `ready/<company_slug>/<Candidate_Name>_CV_<company_slug>.pdf`:

```bash
# Option A: pass candidate name as the 3rd CLI argument
./build_cv.py ready/acme_corp/cv_draft.md acme_corp "Alex Morgan"

# Option B: set CANDIDATE_NAME once in your shell or .env
export CANDIDATE_NAME="Alex Morgan"
./build_cv.py ready/acme_corp/cv_draft.md acme_corp
```

### 5. Run the Multi-Agent Workflow

Load `AGENT_INSTRUCTIONS.md` as the system/task prompt for your browser-enabled AI agent runtime (e.g., an autonomous coding/browser agent with local filesystem access and a browser subagent):

1. The agent reads `profile.md`, `constraints.md`, and `applied_log.md`.
2. It discovers up to 5 qualifying, non-duplicate remote listings per batch.
3. For each role, it writes `ready/<company_slug>/cv_draft.md`, compiles the PDF via `./build_cv.py`, and generates `interview_prep.md` when needed.
4. Standard forms are submitted and archived to `archive/<company_slug>/`; complex forms, CAPTCHAs, and external ATS portals are held in `ready/<company_slug>/` with status `needs_manual`.

---

## License

MIT
