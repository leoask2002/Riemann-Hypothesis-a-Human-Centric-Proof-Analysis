# Reporting a correction

For a mathematical correction, give the release commit, operation or junction ID, the exact source statement and the first implication you dispute. State the needed hypothesis, what the historical source actually proves, and the effect on downstream conclusions. Include a primary locator and earliest verifiable public date for a proposed historical match. Preserve both the old and revised verdict when an assignment changes.

For a computational correction, identify the input checksum, operating system, interpreter or Lean version, exact command and observed output. A minimal counterexample is welcome. A citation count, cluster agreement score, or edge in the formal graph has its own meaning; explain which claim your correction affects.

Start by running `python scripts/verify.py`. For a change to a mathematical ledger, regenerate the reader tables with `python scripts/export_atlas.py`, update the dated release manifest with the reason for changed hashes, and regenerate the atlas. Include a failing and passing check for the changed proposition where possible.