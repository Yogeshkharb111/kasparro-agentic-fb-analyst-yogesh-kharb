import os
import json
import yaml
from datetime import datetime
from src.agents.data_agent import DataAgent
from src.agents.planner_agent import PlannerAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator_agent import EvaluatorAgent
from src.agents.creative_agent import CreativeAgent

class Orchestrator:
    def __init__(self, config_path='config/config.yaml'):
        with open(config_path, 'r', encoding='utf-8') as f:
            self.cfg = yaml.safe_load(f)
        self.data_agent = DataAgent(self.cfg)
        self.planner = PlannerAgent()
        self.insight_agent = InsightAgent()
        self.evaluator = EvaluatorAgent(self.cfg)
        self.creative_agent = CreativeAgent(self.cfg)

    def run(self, task_text: str):
        now = datetime.utcnow().isoformat()
        safe_now = now.replace(':','-')
        os.makedirs(self.cfg.get('reports_dir', 'reports'), exist_ok=True)
        os.makedirs(self.cfg.get('logs_dir', 'logs'), exist_ok=True)

        plans = self.planner.decompose(task_text)
        df, summary = self.data_agent.load_and_summarize()

        hypotheses = self.insight_agent.generate_hypotheses(summary, df, plans)
        validated = self.evaluator.validate_hypotheses(hypotheses, df)

        creatives = self.creative_agent.generate_for_low_ctr(df)

        insights_path = os.path.join(self.cfg['reports_dir'], 'insights.json')
        creatives_path = os.path.join(self.cfg['reports_dir'], 'creatives.json')
        report_path = os.path.join(self.cfg['reports_dir'], 'report.md')

        with open(insights_path, 'w', encoding='utf-8') as f:
            json.dump(validated, f, indent=2)
        with open(creatives_path, 'w', encoding='utf-8') as f:
            json.dump(creatives, f, indent=2)

        # simple report
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(f"# Report generated {now}\n\n")
            f.write("## Top hypotheses\n")
            # numbered hypotheses with short evidence snippet
            for i, h in enumerate(validated, start=1):
                hypothesis = h.get('hypothesis')
                confidence = h.get('confidence')
                evidence = h.get('evidence', {})
                # stringify a short evidence preview
                try:
                    import json as _json
                    ev_text = _json.dumps(evidence, ensure_ascii=False)
                except Exception:
                    ev_text = str(evidence)
                if len(ev_text) > 300:
                    ev_text = ev_text[:300] + '...'
                f.write(f"{i}. {hypothesis} (confidence: {confidence})\n")
                f.write(f"   Evidence preview: {ev_text}\n")
            f.write('\n')
            f.write('## Creative recommendations summary\n')
            f.write(f"Produced {len(creatives)} creative suggestions for low-CTR campaigns.\n")

        # logs
        log = {
            'task': task_text,
            'time': now,
            'plans': plans,
            'insights_file': insights_path,
            'creatives_file': creatives_path
        }
        with open(os.path.join(self.cfg['logs_dir'], f'run_{safe_now}.json'), 'w', encoding='utf-8') as f:
            json.dump(log, f, indent=2)

        print('Outputs written: ', insights_path, creatives_path, report_path)
