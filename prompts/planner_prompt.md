Planner prompt (structured):

Task: Decompose the user's natural language instruction into a short ordered list of subtasks. Output JSON: {"steps": [{"id":int, "task":str, "notes":str}]}

Think -> Analyze -> Conclude flow.

If a generated plan contains low-confidence steps (e.g., requires additional data), add a "retry_reason" field.
