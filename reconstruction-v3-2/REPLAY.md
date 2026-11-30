# Reproduce the historical reconstruction · edition 3.2

Download the edition 3.2 ZIP and extract it. The full decision table is also attached as a separate CSV. Each row gives its earlier decision, its current decision, the producer and consumer, and the earlier register for its provenance. The archive includes the byte-identical edition 3.1 ZIP, which in turn contains edition 3. The original release is pinned at 40e56bab026552e089d7afcfeff08d2defb9c005. [Original public source](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005)

## Portable audit

From the root of the extracted archive, run this command with Python 3.10 or later. Pass the path to the downloaded archive.

```bash
python reconstruction-v3-2/bundle32.py --verify /path/to/rh-historical-reconstruction-v3-2.zip
```

The checker extracts the evidence into a new temporary directory, verifies every file digest, regenerates the 100 decisions, checks the saved type and body dependency paths, and reconstructs the earlier editions' arithmetic controls. The elementary checks in this edition cover the finite matrix transports, flag multiplicities, rank sums and residues for the positive character example. They check the implementation and finite examples. The proofs of the uniform implications are in the named reports.

## Recompute the class group

Run the following from the extracted root with PARI/GP 2.19.1. The GP script calls `bnfcertify`, checks which automorphism is Frobenius at each of three primes, and determines its scalar action on the order-19 quotient. It then checks the specified character and trace. The expected output and distribution digest are in **pari-replay.json**. Two members of the same research team ran this calculation in the edition audit. [PARI/GP distribution](https://pari.math.u-bordeaux.fr/pub/pari/windows/Pari64-2-19-1.exe)

```bash
gp -fq reconstruction-v3-2/one-char.gp
```

## Rebuild the declaration paths

For this check, also extract the nested edition 3.1 and edition 3 archives at the same root. Restore the source blocks, original source ZIP and indexed declaration graph following the instructions in the edition 3 archive. The portable archive contains the path receipts and the scripts. The following command queries the full graph, rechecks every referenced pinned Lean file and source line in this edition, and regenerates **routes.json**. Compare that file to the separately extracted copy in the original edition 3.2 ZIP. The five endpoint IDs are 1022210 through 1022214. [Earlier replay and source instructions](../reconstruction-v3-1/REPLAY.md)

```bash
python reconstruction-v3-2/replay32.py --graph --ledger
```

An empty path is a tested finding for that anchor and export. A nonempty path records the ordered declaration IDs and whether each adjacent prerequisite is referenced in the type, body, or both. A path does not establish its historical antecedent. The signed-moment and conductor arguments, the earlier numerical window controls and the frozen historical registers remain available in the nested archives. The original Lean files were inspected using the pinned source and compiled dependency data. A fresh Lean build and external specialist review were outside the verification performed in this edition.
