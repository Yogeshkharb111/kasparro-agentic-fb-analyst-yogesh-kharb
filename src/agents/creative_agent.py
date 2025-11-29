from collections import Counter
import re

class CreativeAgent:
    def __init__(self, cfg):
        self.cfg = cfg

    def _extract_keywords(self, messages, topk=10):
        words = []
        for m in messages.dropna().astype(str):
            tokens = re.findall(r"[a-zA-Z\-']+", m.lower())
            words.extend([t for t in tokens if len(t)>2])
        c = Counter(words)
        return [w for w,_ in c.most_common(topk)]

    def _make_variations(self, keywords):
        ctas = ['Shop now','Get yours','Limited offer','Buy today','Try risk-free']
        bases = [
            f"Upgrade your drawer with {', '.join(keywords[:2])}",
            f"Feel the difference: {keywords[0]} and comfort",
            f"No ride-up. No itch. {keywords[0].capitalize()} tested.",
        ]
        variants = []
        for b in bases:
            for cta in ctas:
                variants.append({'headline': b, 'cta': cta, 'message': f"{b} — {cta}."})
        return variants

    def generate_for_low_ctr(self, df):
        out = []
        threshold = self.cfg.get('ctr_low_threshold', 0.012)
        grouped = df.groupby('campaign_norm')
        for name, g in grouped:
            avg_ctr = float(g['ctr'].dropna().mean() or 0)
            if avg_ctr < threshold:
                keywords = self._extract_keywords(g['creative_message'])
                variants = self._make_variations(keywords or ['comfort','breathable'])
                out.append({
                    'campaign': name,
                    'avg_ctr': avg_ctr,
                    'num_ads': int(len(g)),
                    'suggestions': variants[:8]
                })
        return out
