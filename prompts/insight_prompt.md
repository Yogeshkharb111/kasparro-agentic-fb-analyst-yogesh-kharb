Insight prompt (structured):

Input: data summary (rows, campaigns, date_range, avg_ctr, avg_roas), top creative messages, platform stats.

Produce JSON array of hypotheses: {"hypothesis":str, "reasoning":str, "signal":str}

Reasoning steps: Think -> Analyze signals -> Conclude hypothesis.

If uncertain, include "confidence_note" and suggest which quantitative checks needed.
