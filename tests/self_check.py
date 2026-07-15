import subprocess, sys
p=subprocess.run([sys.executable,'src/agent_skill_readme_claim_auditor.py','examples/skill_README.md'], text=True, capture_output=True)
assert p.returncode==1 and 'overconfident claim' in p.stdout
print('self-check passed')
