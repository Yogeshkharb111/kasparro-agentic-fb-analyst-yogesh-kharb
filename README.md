
# kasparro-agentic-fb-analyst-yogesh-kharb

Agentic Facebook Ads Performance Analyst — Kasparro Applied AI Engineer Assignment

## Overview

A **multi-agent system** that analyzes Facebook Ads performance data, generates structured hypotheses about ROAS changes, validates them quantitatively, and produces creative recommendations for low-CTR campaigns.

**Key Features:**
- 📊 Automated performance data analysis (CTR, ROAS, spend patterns)
- 🧠 Multi-agent hypothesis generation and validation
- 🎯 Creative recommendations for underperforming campaigns
- 🔄 Fully reproducible with seeded randomness
- ✅ Built-in evaluator tests

---

## Quick Start
1. Create and activate a Python virtual environment and install requirements:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -3.11 -m pip install -r requirements.txt
```

2. Run the analysis (sample mode enabled by default):

```powershell
py -3.11 run.py "Analyze ROAS drop"
```

3. Verify outputs:

```powershell
py -3.11 scripts\verify_outputs.py
# expected: OK: All basic checks passed
```

Where outputs are written
- `reports/insights.json` — validated hypotheses with `confidence` and `evidence`
- `reports/creatives.json` — creative suggestions for low-CTR campaigns
- `reports/report.md` — human-readable summary for marketers
- `logs/` — run metadata JSON (one file per run)

Project structure
-----------------
Top-level layout:

```
README.md
requirements.txt
config/config.yaml
run.py
src/
	agents/
		data_agent.py
		planner_agent.py
		insight_agent.py
		evaluator_agent.py
		creative_agent.py
	orchestrator.py
prompts/
agent_graph.md
data/                              # sample dataset included
reports/                            # generated outputs
logs/                               # run logs
scripts/verify_outputs.py
```

Configuration and reproducibility
--------------------------------
- `config/config.yaml` controls:
	- `data_path`: path to CSV (default `data/synthetic_fb_ads_undergarments.csv`)
	- `sample_mode`: `true`/`false` to run on a small sample for quick testing
	- `sample_rows`: number of rows when sample mode is enabled
	- `ctr_low_threshold`: threshold to consider a campaign as low-CTR
	- `seed`: RNG seed for deterministic behavior where used

To run on the full dataset, set `sample_mode: false` in `config/config.yaml` and re-run `run.py`.

Example outputs (short excerpts)
--------------------------------
- `reports/insights.json` (first hypothesis):

```json
{
	"hypothesis": "ROAS change is correlated with CTR changes (creative performance).",
	"confidence": 0.65,
	"evidence": { "ctr_roas_corr": 0.17 }
}
```

- `reports/creatives.json` (one campaign suggestion):

```json
{
	"campaign": "men bold colors drop",
	"avg_ctr": 0.01039,
	"suggestions": [ { "headline": "Upgrade your drawer with men, inner", "cta": "Shop now" } ]
}
```

How to check correctness (quick checklist)
----------------------------------------
1. Pipeline completes without error and writes files listed above.
2. Run `py -3.11 scripts\verify_outputs.py` — it performs basic schema and presence checks.
3. Spot‑check `reports/insights.json` and `reports/creatives.json` for expected keys and numeric ranges.
4. Run twice (same `seed` in config) — seeded parts should be deterministic.


Tests
-----
Basic evaluator test included in `tests/test_evaluator.py`.
To run:
```powershell
py -3.11 -m pip install pytest
py -3.11 -m pytest -q
# expect: 1 passed in ...
```

How to submit (GitHub workflow)
-------------------------------
1. Initialize a git repo in your project folder:
	```powershell
	git init
	git add .
	git commit -m "Initial commit: project scaffold"
	# Make at least 2 more commits for features/fixes
	git commit -am "Add evaluator test"
	git commit -am "README and report formatting improvements"
	git tag v1.0
	git remote add origin https://github.com/<your-username>/kasparro-agentic-fb-analyst-<firstname-lastname>.git
	git push -u origin main --tags
	# Create a PR titled 'self-review' describing design choices
	# Example PR text: "This PR implements the agentic Facebook Ads analyst. See README for architecture, outputs, and validation."
	# Attach example outputs and logs in the PR if required.
	# Copy the repo URL, commit hash, release tag, and CLI command used to produce outputs for submission.
	```

2. Submission checklist:
	- Repo name: `kasparro-agentic-fb-analyst-<firstname-lastname>`
	- Structure: `README.md`, `requirements.txt`, `config/`, `src/`, `prompts/`, `data/`, `logs/`, `reports/`, `tests/`, `Makefile` or `run.sh` (optional)
	- At least 3 commits, `v1.0` tag, PR titled 'self-review'
	- Example outputs and CLI command in README
	- Seeded randomness, config flag for sample/full switch
	- Commit `insights.json`, `creatives.json`, `report.md`, and logs


Git submission checklist (assignment requirements)
-------------------------------------------------
- Repository name: `kasparro-agentic-fb-analyst-<firstname-lastname>`
- Include folders: `src/`, `prompts/`, `config/`, `data/`, `reports/`, `logs/`, `tests/` (if present)
- At least 3 commits and a `v1.0` release tag
- Create a PR titled `self-review` describing design choices
- Include example outputs and exact CLI commands in `README.md` (this file)

Notes & limitations
-------------------
- Creative generation is template + keyword based (no LLM integration). For higher-quality creative drafts, integrate an LLM prompt or TF‑IDF clustering.
- Evaluator uses simple statistical checks (Pearson correlation, coefficient of variation). For causal claims, add time-series change-point detection or A/B test results.

Author
------
Yogesh Kharb (project workspace)

---

## Submission & Contact

Short submission summary (full checklist in `SUBMISSION.md`):

- **Contact (email):** yogeshkharb111@gmail.com
- **Repository:** https://github.com/Yogeshkharb111/kasparro-agentic-fb-analyst-yogesh-kharb
- **Latest commit (example):** c24658a (latest); v1.0 tag at d85e13d
- **Release tag:** v1.0
- **Command to reproduce:**

```powershell
py -3.11 run.py "Analyze ROAS drop"
```

- **Config used (sample):** `sample_mode: true`, `seed: 42`, `sample_rows: 200`

If you want to include different commit/tag or run configuration when submitting, update `SUBMISSION.md` or contact via the email above.

