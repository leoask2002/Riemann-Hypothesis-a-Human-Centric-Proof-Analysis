"""Authenticate all inline links to pinned Lean source in the version-three research reports."""
import collections
import json
import re
from pathlib import Path
from inspect_release import index, lines


HERE = Path(__file__).resolve().parent
PIN = '40e56bab026552e089d7afcfeff08d2defb9c005'
URL = re.compile(r'https://github\.com/leanprover-community/riemann-hypothesis/blob/([^/]+)/([^\s)#]+)(?:#L(\d+)(?:-L(\d+))?)?')


def main():
    links = collections.defaultdict(set)
    failures = []
    for report in sorted(HERE.glob('*.md')):
        for pin, path, start, end in URL.findall(report.read_text(encoding='utf-8')):
            if pin != PIN or not path.startswith('src/') or 'lean/' + path not in index:
                failures.append((report.name, path, 'file', [n for n in index if n.endswith('/' + path.split('/')[-1])]))
                continue
            if start and not 1 <= int(start) <= int(end or start) <= len(lines(path[4:])):
                failures.append((report.name, path, 'line', start, end))
                continue
            links[(path, start, end)].add(report.name)
    if failures:
        print(json.dumps(failures, indent=1))
        raise SystemExit(1)
    result = {'release':PIN, 'source_files':len({k[0] for k in links}), 'distinct_citations':len(links),
              'anchors':[{'file':p, 'first_line':s, 'last_line':e or s, 'reports':sorted(v)} for (p,s,e),v in sorted(links.items())]}
    (HERE / 'report-source-receipt.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(f"{result['distinct_citations']} unique citations in {result['source_files']} original source files")


if __name__ == '__main__':
    main()
