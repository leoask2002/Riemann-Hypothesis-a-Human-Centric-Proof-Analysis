"""Read the full compiled-environment projection, preserving shared constants as nodes."""
from pathlib import Path
from paths import check,HASHES
import sys,duckdb

def run(work,out):
    if not __debug__:raise ValueError("Enable assertions")
    out.mkdir(exist_ok=True,parents=True)
    check(work/"decl_edges.csv.gz","0e450a0120add04c917c574150a2898db6c07c87e1da9623d2eafe506ddc2025")
    check(work/"decls.csv.gz",HASHES["decls.csv.gz"])
    db=duckdb.connect()
    db.sql("set memory_limit='6GB';set threads=4;set preserve_insertion_order=false")
    db.execute("set temp_directory=?",[str(out/"scratch")])
    db.execute("""create table d as select decl,kind,substr(file,5) file,start_line,end_line,in_cone,
                n_constants_in_cone as owned,n_shared_aux_in_cone as helpers
                from read_csv(?,quote='"',escape='"')""",[str(work/"decls.csv.gz")])
    db.execute("""create table e as select src,src_kind='decl' s,dst,dst_kind='decl' t,
         case via when 'type' then 1 when 'value' then 2 else error('label') end::utinyint f
         from read_csv(?,quote='"',escape='"',all_varchar=true)
         where src_kind in ('decl','constant') and dst_kind in ('decl','constant')""",[str(work/"decl_edges.csv.gz")])
    assert db.sql("select count(*) from e").fetchone()==(20372294,)
    db.sql("""create table nodes as select row_number() over(order by named desc,name)::int-1 id,*
         from (select decl as name,true named from d union all
           select x,false from (select src x from e where not s union select dst x from e where not t))""")
    print(db.sql("select named,count(*) from nodes group by all").fetchall(),flush=True)
    db.sql("""create table arc as select a.id c,b.id p,f from e join nodes a on a.name=e.src and s=a.named
              join nodes b on b.name=e.dst and t=b.named""")
    db.sql("drop table e")
    assert db.sql("select count(*),countif(c=p),count(distinct(c,p,f)) from arc").fetchone()==(20372294,0,20372294)
    db.sql("""select c,p,sum(f)::utinyint flags from arc group by all order by c,p""").write_parquet(
         str(out/"env-links.parquet"),compression='zstd')
    db.sql("""select n.*,d.* exclude(decl,visible) from nodes n left join (select *,true as visible from d) d on n.named=d.visible and n.name=d.decl
            order by id""").write_parquet(str(out/"env-nodes.parquet"),compression='zstd')
    print("Compiled references checked")

if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
