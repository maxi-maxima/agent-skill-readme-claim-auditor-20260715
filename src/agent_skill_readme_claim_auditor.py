import argparse, re, pathlib
CLAIMS=[('guarantee',r'guarantee|always|never fails|100%'),('secret risk',r'token|api[_ -]?key|password|cookie'),('missing install',r'install|setup|usage|run'),('missing license',r'license|mit|apache|bsd')]
def audit(path):
    text=pathlib.Path(path).read_text(encoding='utf-8', errors='ignore')
    lines=text.splitlines(); findings=[]
    for i,l in enumerate(lines,1):
        if re.search(CLAIMS[0][1],l,re.I): findings.append((i,'overconfident claim',l.strip()))
        if re.search(CLAIMS[1][1],l,re.I) and not re.search(r'redact|never|avoid|do not',l,re.I): findings.append((i,'possible secret-handling claim needs policy',l.strip()))
    for label,pat in CLAIMS[2:]:
        if not re.search(pat,text,re.I): findings.append((0,label,'section not found'))
    return findings
def main(argv=None):
    ap=argparse.ArgumentParser(description='Audit AI agent skill README claims before publishing.')
    ap.add_argument('readme'); args=ap.parse_args(argv)
    findings=audit(args.readme)
    print(f'claim_audit_findings={len(findings)}')
    for line,kind,msg in findings: print(f'{line}: {kind}: {msg}')
    return 1 if any('overconfident' in f[1] for f in findings) else 0
if __name__=='__main__': raise SystemExit(main())
