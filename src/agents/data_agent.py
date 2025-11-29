import pandas as pd
import numpy as np
from typing import Tuple

class DataAgent:
    def __init__(self, cfg):
        self.cfg = cfg

    def load_and_summarize(self) -> Tuple[pd.DataFrame, dict]:
        path = self.cfg.get('data_path', 'data/synthetic_fb_ads_undergarments.csv')
        sample_mode = self.cfg.get('sample_mode', True)
        df = pd.read_csv(path, parse_dates=['date'], dayfirst=False)

        # Basic cleaning
        df['campaign_norm'] = df['campaign_name'].astype(str).str.lower().str.replace('[^a-z0-9]+',' ', regex=True).str.strip()
        # Ensure numeric
        for col in ['spend','impressions','clicks','ctr','purchases','revenue','roas']:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')

        if sample_mode:
            n = min(self.cfg.get('sample_rows', 200), len(df))
            df = df.sort_values('date').head(n)

        # Summary
        summary = {
            'rows': len(df),
            'campaigns': int(df['campaign_norm'].nunique()),
            'date_range': [str(df['date'].min()), str(df['date'].max())],
            'avg_ctr': float(df['ctr'].dropna().mean()),
            'avg_roas': float(df['roas'].dropna().mean())
        }

        # Add daily aggregated roas per campaign
        agg = df.groupby(['campaign_norm','date']).agg({'spend':'sum','revenue':'sum'}).reset_index()
        agg['roas'] = agg['revenue'] / agg['spend'].replace({0:np.nan})
        summary['sample_agg_rows'] = len(agg)

        return df, summary
