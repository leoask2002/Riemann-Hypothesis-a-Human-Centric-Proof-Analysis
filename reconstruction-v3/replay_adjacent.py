"""Trace the additional adjacent-rank operation, retaining typed and body edges."""
import json
from pathlib import Path
from route_audit import PIN, EXPORTS, connect, find_paths, incoming, lines


HERE = Path(__file__).resolve().parent
START = (15286, 15287, 698202, 698203)
MIDDLE = (247090, 555558, 555072)


def main():
    db = connect()
    starts, premises = incoming(db, db.execute('select count(*) from nodes').fetchone()[0])
    routes = {}
    for end in (*MIDDLE, *EXPORTS):
        for (begin, _), seq in find_paths(end, set(START + MIDDLE) - {end}, starts, premises).items():
            if seq:
                flags = [db.execute('select kind_mask from edges where prerequisite=? and consumer=?',
                                    pair).fetchone()[0] for pair in zip(seq, seq[1:])]
                routes[f'{begin}>{end}'] = {'nodes':seq, 'edge_masks':flags}
    masks = {str(begin): [end for end in EXPORTS if f'{begin}>{end}' in routes] for begin in START + MIDDLE}
    print(masks)
    assert all(masks[str(begin)] == EXPORTS for begin in (15286, 15287, 698202, 698203, 555558, 555072))
    assert not masks['247090']
    headers = {}
    for node in sorted({n for p in routes.values() for n in p['nodes']}):
        row = dict(db.execute('select name,file,line from nodes where id=?', (node,)).fetchone())
        row['text'] = lines(row['file'])[row['line']-1]
        headers[str(node)] = row
    assert 'hK.2.2' in lines(headers['555558']['file'])[91]
    assert 'hK.2.1' in lines(headers['555072']['file'])[40]
    result = {'pin':PIN,'id':'R06','frozen_rows':63,'exports_by_anchor':masks,'headers':headers,'paths':routes,
              'direct_body_projections':{'555558:92':'hK.2.2','555072:41':'hK.2.1'},
              'negative_control':'Parallel 247090 has no route to these exports.'}
    (HERE/'adjacent-route.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(len(headers),'headers;',len(routes),'positive routes')


if __name__ == '__main__':
    main()
