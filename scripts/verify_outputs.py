import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(__file__))
REPORTS = os.path.join(ROOT, 'reports')

def fail(msg):
    print('FAIL:', msg)
    sys.exit(2)

def check_file(path):
    if not os.path.exists(path):
        fail(f'Missing file: {path}')
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        fail(f'Invalid JSON in {path}: {e}')

def main():
    insights_path = os.path.join(REPORTS, 'insights.json')
    creatives_path = os.path.join(REPORTS, 'creatives.json')
    report_md = os.path.join(REPORTS, 'report.md')

    insights = check_file(insights_path)
    creatives = check_file(creatives_path)

    if not isinstance(insights, list):
        fail('insights.json should be a JSON array')
    if not insights:
        fail('insights.json is empty')

    # Basic schema checks
    for i, h in enumerate(insights[:10]):
        if 'hypothesis' not in h or 'confidence' not in h or 'evidence' not in h:
            fail(f'insights[{i}] missing required keys')

    if not isinstance(creatives, list):
        fail('creatives.json should be a JSON array')

    for i, c in enumerate(creatives[:10]):
        if 'campaign' not in c or 'avg_ctr' not in c or 'suggestions' not in c:
            fail(f'creatives[{i}] missing required keys')
        if not isinstance(c['suggestions'], list):
            fail(f'creatives[{i}].suggestions should be a list')

    if not os.path.exists(report_md):
        fail('report.md not found')

    print('OK: All basic checks passed')
    sys.exit(0)

if __name__ == '__main__':
    main()
