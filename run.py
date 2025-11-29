import sys
from src.orchestrator import Orchestrator

def main():
    task = 'Analyze ROAS drop'
    if len(sys.argv) > 1:
        task = sys.argv[1]
    orch = Orchestrator()
    orch.run(task)

if __name__ == '__main__':
    main()
