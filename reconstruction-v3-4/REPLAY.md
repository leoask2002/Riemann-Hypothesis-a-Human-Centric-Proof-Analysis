# Edition 3.4 · source archive and replay

The archive contains all 100 register rows, the mathematical derivations, the two dated Lean wrappers and their GitHub receipts, pinned dependency paths, exact finite computations, the frozen edition 3.3 archive and its historical companion. The manifest records SHA-256 checksums.

Edition 3.4 includes two separately named supplements, on exceptional residual images at separating primes and on the absolute evaluation-height test. The reconciled register links to both. The complete archive verifies offline against its manifest.

From an extracted copy with Python 3.10 or later, run

```text
python reconstruction-v3-4/bundle34.py --verify /path/to/rh-historical-reconstruction-v3-4.zip
```

Add the option `--gp /path/to/gp` with PARI/GP 2.19.1 to rerun the seven arithmetic computations, including the new census of 1,260 primitive odd characters grouped by conductor. The Python standard-library replay separately checks the oriented Bernoulli and character tests, the Chow exponent sum and explicit projective-line determinants, the dyadic cutoff, the small-conductor tail, and the exact historical wrappers and receipts. The verification receipt gives the observed outputs.

To recreate the type/body paths and source locators with the original project database present, run

```text
python reconstruction-v3-4/build34.py
python reconstruction-v3-4/replay34.py --graph
```

To refresh the public GitHub records separately, run `python reconstruction-v3-4/earlier_records.py --fetch`. The enclosed record already contains the data needed for offline verification. Historical source checks and the mathematical scope of each computation are specified on the corresponding proof pages. The replay does not kernel-check the new mathematical prose.
