"""Replay V20 with exact field masses, including the residual category."""
import csv
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[2]
tables=defaultdict(dict)
with (root/'analysis/fields_output/field-summary.csv').open(encoding='utf-8',newline='') as f:
    for r in csv.DictReader(f):
        fields=tables[r['population']]
        assert r['field'] not in fields
        fields[r['field']]=F(r['node_mass']),float(r['share_of_population'])
assert len(tables)==6
for fields in tables.values():
    den=sum(m for m,_ in fields.values())
    assert len(fields)==19 and fields['Unclassified'][0]>0
    assert all(m.denominator in (1,2) and float(m/den)==v for m,v in fields.values())
u={k:m for k,(m,_) in tables['union_theorems'].items()}
n=sum(u.values())
two=u['Algebraic geometry']+u['Arithmetic geometry']
assert n==648297 and two==389667 and u['Analytic number theory']==2751 and u['Unclassified']==94014
assert 2*two>n and F(60,100)<two/n<F(61,100)
assert two/(n-u['Unclassified'])>F(7,10)
assert 243+214+39==496 and 214+39>496//2
rent,mortgage,own=3496+362,3839+950,1170+183
assert (rent,mortgage,own)==(3858,4789,1353) and rent+mortgage+own==10000
print('114 shares, geometry',two/n,'excluding unclassified',two/(n-u['Unclassified']),
      'coalition',F(214+39,496),'mortgage minus rent',F(mortgage-rent,10000))
