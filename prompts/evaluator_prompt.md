Evaluator prompt (structured):

Input: hypotheses and dataset summary + available aggregated metrics.

For each hypothesis, specify quantitative checks (correlation test, variance across platforms, spend CV, message frequency). Output JSON with evidence snippets and a numeric confidence (0-1).

Include reflection: if evidence is weak, propose next data to collect or threshold changes.
