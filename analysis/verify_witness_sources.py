"""Resolve every published pillar witness anchor against the original archive bytes."""
import argparse
import csv
import json
from collections import defaultdict
from contextlib import ExitStack
from pathlib import Path

from audit_source import authenticated_parts, regular_members


def verify(archive_dir, witnesses, output):
    nodes = json.loads(witnesses.read_text(encoding='utf-8'))['nodes']
    by_file = defaultdict(list)
    for node in nodes.values():
        by_file[node['file']].append(node)
    lines = []
    with ExitStack() as stack:
        parts, _ = authenticated_parts(archive_dir, stack)
        for path, raw in regular_members(parts):
            relative_name = path.partition('src/')[2]
            if relative_name not in by_file:
                continue
            source = raw.decode('utf-8').split('\n')
            for node in by_file.pop(relative_name):
                line = node['line']
                if line < 1 or line > len(source):
                    raise ValueError((relative_name, line))
                content = source[line-1].rstrip('\r')
                name = node['name'].rsplit('.', 1)[-1]
                lines.append((node['id'], node['name'], relative_name, line, name in content, content.strip()))
    if by_file or len(lines) != len(nodes):
        raise ValueError('Some referenced declaration locations were absent')
    with output.open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'name', 'file', 'published_line', 'short_name_on_line', 'verbatim_source_line'])
        writer.writerows(sorted(lines))
    print(json.dumps({'source_anchors': len(lines), 'same_line_name': sum(row[4] for row in lines),
                      'other_anchors': [(r[1], r[3]) for r in lines if not r[4]]}, ensure_ascii=True))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive_directory', type=Path)
    parser.add_argument('witnesses', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    verify(args.archive_directory, args.witnesses, args.output)
