import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from score_graph import run


class GraphTest(unittest.TestCase):
    def test_diamond_layers_dual_references_targets_and_isolates(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            nodes = base/"nodes.tsv"
            edges = base/"edges.tsv"
            names = ["bottom", "left", "right", "joint", "riemannHypothesis", "isolated"]
            nodes.write_text("id\tname\tfile\tline\tkind\n"+"".join(
                f"{i+1}\t{name}\tMain.lean\t{i+1}\ttheorem\n" for i,name in enumerate(names)
            ), encoding="utf-8")
            edges.write_text("prerequisite_id\tconsumer_id\tkind\n"+
                             "1\t2\ttype\n1\t2\tvalue\n1\t2\tvalue\n1\t3\tvalue\n"+
                             "2\t4\tvalue\n3\t4\tvalue\n4\t5\tvalue\n4\t4\tvalue\n", encoding="utf-8")
            run(nodes, edges, base/"out", 8)
            with closing(sqlite3.connect(base/"out/rankings.sqlite")) as db:
                result=db.execute("SELECT direct,w2,w3,w4,mixed23,type_users,body_users,target_mask,target_distance FROM ranked WHERE name='bottom'").fetchone()
                self.assertEqual(result, (2,2,2,0,4,1,2,1,3))
                self.assertEqual(db.execute("SELECT shell1,shell2,shell3 FROM distinct_shells WHERE id=0").fetchone(),(2,1,1))
                self.assertEqual(db.execute("SELECT heat,target_distance FROM ranked WHERE name='isolated'").fetchone(),(0,-1))
                self.assertEqual(db.execute("SELECT kind_mask FROM edges WHERE prerequisite=0 AND consumer=1").fetchone(),(3,))
                self.assertEqual(db.execute("SELECT COUNT(*) FROM edges").fetchone(),(5,))
            info=json.loads((base/"out/summary.json").read_text())
            self.assertEqual(info["target_closures"]["riemannHypothesis"]["inclusive_nodes"],5)


if __name__ == "__main__":
    unittest.main()
