import numpy as np
from collections import Counter

class InsightAgent:
    def __init__(self):
        pass

    def generate_hypotheses(self, summary, df, plans):
        hypotheses = []

        # Hypothesis 1: ROAS drop linked to CTR drop
        avg_ctr = summary.get('avg_ctr', None)
        avg_roas = summary.get('avg_roas', None)
        hypotheses.append({
            'hypothesis': 'ROAS change is correlated with CTR changes (creative performance).',
            'reasoning': 'CTR is a leading indicator for conversion flow; fewer clicks reduce purchases and revenue.',
            'signal': 'ctr_vs_roas_correlation'
        })

        # Hypothesis 2: Audience or platform shifts drove performance
        hypotheses.append({
            'hypothesis': 'Audience mix or platform shifts (Facebook/Instagram/country) caused ROAS changes.',
            'reasoning': 'Different platforms/countries have varied CPAs and conversion behavior.',
            'signal': 'audience_platform_drift'
        })

        # Hypothesis 3: Spend concentration and budget changes caused noise
        hypotheses.append({
            'hypothesis': 'Large spend spikes or zero-spend days caused unstable ROAS.',
            'reasoning': 'Spend volatility can shift auction dynamics, affecting performance.',
            'signal': 'spend_volatility'
        })

        # Hypothesis 4: Creative fatigue or repeated messaging underperformed
        hypotheses.append({
            'hypothesis': 'Creative fatigue: repeated creative messages lead to audience fatigue and lower CTR.',
            'reasoning': 'Repeated messages reduce novelty and click interest.',
            'signal': 'creative_repetition'
        })

        return hypotheses
