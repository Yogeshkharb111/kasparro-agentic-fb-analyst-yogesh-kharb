# Agent Graph — Roles & Data Flow

Overview:

- Planner Agent: Receives user query and decomposes into subtasks (data summary, hypothesis generation, validation, creative generation).
- Data Agent: Loads dataset, cleans fields (normalizes `campaign_name`), and computes summary statistics (avg CTR, avg ROAS, aggregated time series).
- Insight Agent: Proposes structured hypotheses (e.g., CTR-roas correlation, audience drift, spend volatility, creative fatigue) with reasoning tokens.
- Evaluator Agent: Runs quantitative checks (correlations, platform ROAS variance, spend CV, message repetition) and returns confidence and evidence.
- Creative Improvement Generator: For campaigns with CTR below threshold, extracts keywords from existing creative messages and composes headline/CTA/message variants.

Data flow:

User -> Planner -> Data Agent -> (summary, df)
Planner + summary -> Insight Agent -> hypotheses
Hypotheses + df -> Evaluator -> validated hypotheses
df -> Creative Agent -> creatives.json

Outputs: `reports/insights.json`, `reports/creatives.json`, `reports/report.md`, and `logs/*`

Reflection & Retry:

Each agent returns structured signals and confidence. Low-confidence hypotheses (<0.5) are flagged for re-analysis; planner can re-run with alternate thresholds.
