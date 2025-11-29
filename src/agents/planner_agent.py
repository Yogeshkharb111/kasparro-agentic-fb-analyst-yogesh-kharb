class PlannerAgent:
    def __init__(self):
        pass

    def decompose(self, user_task: str):
        # Very small planner: decompose into analysis subtasks
        plan = [
            {'id': 1, 'task': 'load_and_summarize_data'},
            {'id': 2, 'task': 'detect_roas_trends'},
            {'id': 3, 'task': 'generate_hypotheses'},
            {'id': 4, 'task': 'validate_hypotheses'},
            {'id': 5, 'task': 'generate_creatives_for_low_ctr'}
        ]
        return plan
