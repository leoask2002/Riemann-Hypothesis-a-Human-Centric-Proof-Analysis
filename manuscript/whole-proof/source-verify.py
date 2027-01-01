"""Check the recorded dispositions from raw directed links and source text. No writes."""
from collections import defaultdict, Counter
from functools import cache
import csv, hashlib, json, re, sys
from pathlib import Path
import duckdb

def run(lean, base, env, out):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    db = duckdb.connect()
    db.sql("SET threads=4")
    for table, file in [('n', env/'env-nodes'), ('j', env/'env-join'), ('l', env/'env-links'),
                        ('e', env/'env-examples'), ('x', base/'declarations'), ('k', base/'constants')]:
        db.read_parquet(str(file.with_suffix('.parquet'))).create_view(table)
    db.read_csv(str(env/'env-pending.csv')).create_view('w')
    db.read_csv(str(out/'source-roles.csv')).create_view('r')
    def query(sql, *args):
        return db.execute(sql, args).fetchall()
    assert query("select count(*), count(distinct (producer,consumer)) from r")==[(361,361)]
    assert query("select count(*) from w")==[(361,)]
    assert query("""select count(*) from r join w using(producer,consumer,pending)
                    where prior=assessment""")==[(361,)]
    # Both observed arms run FROM a declared endpoint TO its own dependency.
    # Fetch the induced subgraph in rounds, using the named flag as a stop.
    db.sql("create table roots as select producer d from r union select consumer d from r")
    loc={}
    for d,i,name,f,a,b,old,line,sep,mask in query("""
            select d,id,n.name,n.file,n.start_line,n.end_line,x.file,x.line,j.separate,j.kernel_mask
            from roots join j on d=j.old_id join n using(id) join x on d=x.declaration_id"""):
        loc[d]=(i,name,f,a,b,old,line,sep,mask)
    seen=set()
    front={v[0] for v in loc.values()}
    front.update(i for (i,) in query("select distinct c from r where c is not null"))
    adj=defaultdict(dict)
    unnamed=set()
    names=dict(query('select id,name from n where id in (select c from r)'))
    while front:
        seen.update(front)
        ids=','.join(map(str,front))
        front=set()
        for c,p,flag,name,named in query(f"""
            select c,p,flags,n.name,n.named from l join n on n.id=p where c in ({ids})"""):
            assert p not in adj[c]
            adj[c][p]=flag
            names[p]=name
            if not named:
                unnamed.add(p)
                if p not in seen:
                    front.add(p)
    @cache
    def distance(root):
        dist={root:0}
        todo=[root]
        for x in todo:
            for y in adj[x]:
                if y not in dist:
                    dist[y]=1+dist[x]
                    if y in unnamed:
                        todo.append(y)
        return dist
    alternatives=defaultdict(list)
    for a,b,p,c,f in query("select producer,consumer,p,c,flags from e join w using(producer,consumer)"):
        alternatives[a,b].append((p,c,f))
    counts=dict(query("""select l.p,count(*) from l where l.p in
                          (select p from r union select c from r) group by 1"""))
    def records(file):
        with (out/file).open(encoding='utf8') as stream:
            return list(csv.DictReader(stream))
    @cache
    def lines(f):
        return (lean/'src'/f).read_text().splitlines()
    def hits(f,a,b,name):
        key=name.rsplit('.',1)[-1]
        return [i for i in range(a,b+1) if key in re.findall(r"[\w']+",lines(f)[i-1].partition('--')[0])]
    copies={int(t['old_id']):t for t in records('order-copies.csv')}
    copies_seen=set()
    cpt=set()
    equal=0
    for d,(i,name,f,a,b,old,line,sep,mask) in loc.items():
        if not f:
            assert line==0 and name.endswith('Cpt')
            assert lines(old)[944].strip()=='cpt_copy_thms'
            assert query("select aux_rule from k where name=?",name)==[('unranged',)]
            cpt.add(d)
        elif f!=old:
            copies_seen.add(d)
            t=copies[d]
            assert (name,old,line,f,a,b)==(t['name'],t['archive_file'],int(t['line']),t['retained_file'],int(t['start']),int(t['end']))
            assert hits(old,line,line,name) and hits(f,a,b,name),d
            equal+=lines(old)[line-1:line+b-a]==lines(f)[a-1:b]
    assert copies_seen==set(copies) and len(copies)==63
    assert equal==21
    assert cpt=={733313,733320,733323,733329,733333}
    generator='Formalism/HermitianCurvature/HermitianCurvatureProofs/CutCptCopy.lean'
    assert 'elab "cpt_copy_thms"' in lines(generator)[86] and 'copyAll false' in lines(generator)[87]
    assert 's ++ "Cpt"' in lines(generator)[34] and 'value := subst tainted t.value' in lines(generator)[81]
    # Independently test Cpt name substitution at the level of incident constants.
    db.sql("""create table template as select n.id new_id,o.id old_id from n join n o
           on n.name=o.name||'Cpt' where n.id in
           (select id from j join roots on old_id=d where d in (733313,733320,733323,733329,733333))""")
    assert query("select count(*) from template")==[(5,)]
    for oldid,newid in query('select old_id,new_id from template'):
        oldlinks=query(f"select n.name,flags from l join n on p=id where c={oldid}")
        newlinks={(names[p],f) for p,f in adj[newid].items()}
        assert len(oldlinks)==len(newlinks)
        assert all((s,f) in newlinks or (s+'Cpt',f) in newlinks for s,f in oldlinks),newid
    totals=Counter()
    identical=[]
    for row in records('source-roles.csv'):
        a,b=int(row['producer']),int(row['consumer'])
        role=row['role']
        totals[role]+=1
        def endpoint(d,fields):
            i,name,f,lo,hi,file,line,mask,km=loc[d]
            want=(i,name,f or file,lo or 945,hi or 945,file,line,mask,km)
            assert [row[t] for t in fields.split()]==['' if x is None else str(x) for x in want],d
            return i
        x=endpoint(a,'input_id input_name source start end archive_source archive_line input_mask kernel_input')
        y=endpoint(b,'consumer_id consumer_name consumer_source cstart cend archive_consumer archive_consumer_line consumer_mask kernel_consumer')
        left,right=distance(x),distance(y)
        E=alternatives[a,b]
        ok=[(left[p]+right[c],p,c,f) for p,c,f in E if p in left and c in right]
        assert len(ok)==int(row['alternatives'])
        def arm(root,path):
            i=root
            for j,f in json.loads(path):
                assert (i==root or i in unnamed) and adj[i][j]==f
                i=j
            return i
        u,v=arm(x,row['input_arm']),arm(y,row['consumer_arm'])
        file,s,t=row['consumer_source'],int(row['cstart']),int(row['cend'])
        if E:
            p,c,f=map(int,(row['p'],row['c'],row['flags']))
            assert (p,c,f) in E and adj[c][p]==f
            assert (row['p_name'],row['c_name'])==(names[p],names[c])
            assert (int(row['at_p']),int(row['at_c']))==(counts.get(p,0),counts.get(c,0))
            if ok:
                score=sum(len(json.loads(row[k])) for k in ['input_arm','consumer_arm'])
                assert (u,v)==(p,c) and min(ok)==(score,p,c,f)
                assert role==('shared input' if x!=p else 'direct' if y==c else 'mediated')
                assert not row['mentions']
                continue
            assert role=='unreferenced simp helper' and len(E)==1 and not counts.get(c)
            assert p==x and c not in right and re.fullmatch(re.escape(row['consumer_name'])+r'\._simp_\d+_\d+',row['c_name'])
            assert 'simp' in '\n'.join(lines(file)[s-1:t])
        else:
            assert role=='other proof body' and x not in right and b in copies_seen
            assert not any(row[k] for k in 'p c flags p_name c_name at_p at_c'.split())
            original=loc[b][5]
            start=loc[b][6]
            if lines(original)[start-1:start+t-s]==lines(file)[s-1:t]:
                identical.append(a)
                assert row['input_name'].startswith('_private.')
                alternate=row['input_name'].replace(loc[a][5][:-5].replace('/','.'),file[:-5].replace('/','.'))
                assert any(names[k]==alternate and flag==2 for k,flag in adj[y].items())
            file,s=original,start+1
            t=next((i for i in range(start,len(lines(file))) if lines(file)[i] and
                    not lines(file)[i][0].isspace() and lines(file)[i].startswith(
                    ('theorem ','lemma ','end ','def ','namespace ','private ','@','noncomputable ','variable ','section ','open ','instance '))),len(lines(file)))
        assert (u,v)==(x,y)
        actual=hits(file,s,t,row['input_name'])
        assert actual and actual==list(map(int,row['mentions'].split())),(a,b,actual)
    assert sorted(identical)==[489908,1022192]
    for f in records('source-files.csv'):
        assert hashlib.sha256((lean/'src'/f['file']).read_bytes()).hexdigest()==f['sha256']
    print(dict(totals),'copy locations',len(copies_seen),'identical at retained length',equal,'identical private twins',identical,'Cpt',len(cpt))

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
