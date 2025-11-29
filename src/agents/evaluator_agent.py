import numpy as np
import pandas as pd

class EvaluatorAgent:
    def __init__(self, cfg):
        self.cfg = cfg

    def validate_hypotheses(self, hypotheses, df: pd.DataFrame):
        results = []
        # Precompute metrics
        # correlation ctr <-> roas (per day per campaign)
        dfc = df.copy()
        dfc = dfc.dropna(subset=['ctr','roas'])
        corr = None
        try:
            if len(dfc) > 2:
                corr = float(dfc['ctr'].corr(dfc['roas']))
        except Exception:
            corr = None

        # Platform drift: measure ROAS by platform
        platform_stats = df.groupby('platform').agg({'roas':'mean','ctr':'mean'}).to_dict('index')

        # Spend volatility
        spend_cv = df['spend'].dropna().std() / (df['spend'].dropna().mean() + 1e-9)

        # creative repetition: top messages
        top_msgs = df['creative_message'].dropna().value_counts().head(10).to_dict()

        for h in hypotheses:
            s = h.get('signal')
            res = dict(h)
            evidence = {}
            confidence = 0.5
            if s == 'ctr_vs_roas_correlation':
                evidence['ctr_roas_corr'] = corr
                if corr is not None:
                    if abs(corr) > 0.25:
                        confidence = 0.85
                    elif abs(corr) > 0.1:
                        confidence = 0.65
                    else:
                        confidence = 0.35
                else:
                    confidence = 0.3
            elif s == 'audience_platform_drift':
                evidence['platform_stats'] = platform_stats
                # if wide variation in platform roas
                roas_vals = [v.get('roas',0) for v in platform_stats.values()]
                if len(roas_vals) >=2 and np.nanstd(roas_vals)/ (np.nanmean(roas_vals)+1e-9) > 0.4:
                    confidence = 0.75
                else:
                    confidence = 0.4
            elif s == 'spend_volatility':
                evidence['spend_cv'] = float(spend_cv)
                confidence = 0.6 if spend_cv > 0.5 else 0.3
            elif s == 'creative_repetition':
                evidence['top_messages'] = top_msgs
                most_freq = max(top_msgs.values()) if top_msgs else 0
                confidence = 0.7 if most_freq > 5 else 0.35

            res['evidence'] = evidence
            res['confidence'] = round(float(confidence), 2)
            results.append(res)

        return results
