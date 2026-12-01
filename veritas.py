import argparse, json, math, os, uuid
from pathlib import Path
import xml.etree.ElementTree as ET

def analyze(path, minimum):
    if not 0 <= minimum <= 100: raise ValueError('Threshold must be between 0 and 100')
    root = ET.parse(path).getroot()
    if root.tag not in ('testsuite', 'testsuites'): raise ValueError('Expected JUnit XML')
    cases = []
    for case in root.iter('testcase'):
        status = next((s for s in ('error','failure','skipped') if case.find(s) is not None), 'passed')
        seconds = float(case.get('time', '0'))
        if not math.isfinite(seconds) or seconds < 0: raise ValueError('Invalid duration')
        cases.append(dict(name=case.get('name','unnamed'), suite=case.get('classname',''), status=status, seconds=seconds))
    counts = {s: sum(c['status']==s for c in cases) for s in ('passed','failure','error','skipped')}
    executed = len(cases)-counts['skipped']
    rate = 100*counts['passed']/executed if executed else None
    return dict(total=len(cases), counts=counts, pass_rate=rate, threshold=minimum, gate=rate is not None and rate>=minimum and not counts['error'], cases=cases)

def persist(report, dsn):
    import psycopg
    from psycopg.types.json import Jsonb
    with psycopg.connect(dsn) as conn:
        conn.execute('INSERT INTO quality_runs (id, report) VALUES (%s, %s)', (uuid.uuid4(), Jsonb(report)))

def main():
    p=argparse.ArgumentParser(); p.add_argument('xml'); p.add_argument('--minimum',type=float,default=95); p.add_argument('--output',default='web/report.json'); p.add_argument('--persist',action='store_true'); a=p.parse_args()
    report=analyze(a.xml,a.minimum)
    if a.persist: persist(report,os.environ['DATABASE_URL'])
    Path(a.output).parent.mkdir(parents=True,exist_ok=True)
    Path(a.output).write_text(json.dumps(report,indent=2,allow_nan=False),encoding='utf-8')
    return 0 if report['gate'] else 1
if __name__=='__main__': raise SystemExit(main())
