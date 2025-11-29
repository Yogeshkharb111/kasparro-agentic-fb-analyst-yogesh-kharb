import pytest
import yaml
import pandas as pd
from src.agents.evaluator_agent import EvaluatorAgent
from src.agents.data_agent import DataAgent

def test_evaluator_confidence_range():
    cfg = yaml.safe_load(open('config/config.yaml'))
    df, summary = DataAgent(cfg).load_and_summarize()
    hypotheses = [
        {'hypothesis': 'Test correlation', 'signal': 'ctr_vs_roas_correlation', 'reasoning': 'test'}
    ]
    evaluator = EvaluatorAgent(cfg)
    results = evaluator.validate_hypotheses(hypotheses, df)
    for r in results:
        assert 0 <= r['confidence'] <= 1, f"Confidence out of range: {r['confidence']}"
        assert 'evidence' in r, "Missing evidence key"
