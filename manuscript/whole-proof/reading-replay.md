# Replaying Review 19

Run from this directory with Python 3.11 or later, assertions enabled. Set `lean` to a checkout of leanprover-community/riemann-hypothesis at `40e56bab026552e089d7afcfeff08d2defb9c005`. The pin checks fetch versioned upstream files on a cache miss. Use a fresh cache to check retrieval. No Lean rebuild is performed.

```sh
set -eu
out=$(mktemp -d)
python -B argument-map.py "$lean" "$out"
python -B argument-lookup.py "$out"
python -B history.py "$out/history"
python -B argument-status.py "$out/history" "$out"
python -B reading-compare.py "$lean" "$out"
python -B reading-decisions.py "$out"
for f in "$out"/argument-*.csv "$out"/reading-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
python -B loss-nineteen.py
python -B scale-nineteen.py
python -B kummer-nineteen.py
python -B reading-pins.py "$lean" "$out/cache"
```

## Comparing proof readings

[The first segmentation](argument-map.txt) and the three new parts for [arithmetic](reader-arithmetic.txt), [fields](reader-field.txt) and [geometry](reader-geometry.txt) are authored inputs. The second readers received common [declarations](receipts/family-sites.csv), [suppliers](receipts/family-priority.csv), a reading protocol and the Lean checkout. They did not receive the first segmentation for this task. These are separate model readings with shared selection and extraction assumptions. The reader files are frozen before comparing them. The later decision notes consider both readings.

[The parser](argument-map.py) uses [the earlier grammar](argument-replay.md). Defaults preserve the original exports. [The comparator](reading-compare.py) disambiguates seven suffix positions manually. In 242365 the five calls to 242301 at 214–215 fall into groups of two, two and one. In 1268099 the two calls to 1075226 on line 811 feed different projections. The script requires identical position sets and the same six [rejected candidates](receipts/argument-rejected.csv). This tests reproducibility of assignment on the common supplier list. It cannot discover an omitted supplier by agreement.

* [Sites](receipts/reading-sites.csv) and [stages](receipts/reading-steps.csv) carry hashes of the pinned source, with LF between lines and no trailing newline. Out of 554 stages, 57 are contract clauses, 16 context and 23 forwarding. Nonblank lines outside non-context spans number 107 in the first reading and 61 in the second, with 54 in common. The seven new ones cover four heartbeat options, two introductions and the statement of the conductor bound at 242365 line 183, whose proof continues on 184–190. This is an omission in span assignment. Keep line 183 with the entire temporary host argument.
* [Calls](receipts/reading-calls.csv) gives 279 visible positions and 20 unnamed links. The latter are 11 direct and nine through helpers, from 12 distinct suppliers. They include host and number field instances, quotient normality, continuity, discreteness, scalar towers, level nonvanishing, primality, algebra and torsion-freeness. No single token location is assigned for such a link. The [input ledger](receipts/reading-inputs.csv) binds the remaining calls to their stages.
* For each stage form the union of its direct suppliers and all predecessor supports. A [first meeting](receipts/reading-meetings.csv) contains both inputs and has no immediate predecessor already containing both. The [category table](receipts/reading-modes.csv) compares two direct inputs, one direct input, or a join from earlier stages. Multiple first meetings override those labels. Pairs involving context are kept separately. The 67 in the [totals](receipts/reading-totals.csv) column `uncovered` count pairs outside **both** the direct and maximal filters, independently of line coverage.
* [Compare](receipts/reading-pairs.csv) the category and the multiset of full supplier sets at the first meetings, allowing different stage names. The multiset matters even if the union is unchanged. Among 1,494 named pairs, 1,191 agree in category, 1,242 in multiset and 1,052 in both. The union loses suppliers on 132 and gains them on 107, with 13 doing both. The union of meeting lines agrees in 1,232 cases. Neither agreement proves semantic equivalence. The [summary](receipts/reading-summary.csv) uses overlapping G and J groups. Only its union is additive across distinct consumers.
* [The decisions script](reading-decisions.py) expands [the discussions](meet-nineteen.md) into [105 keys](receipts/reading-decisions.csv) and checks exact equality with the selected union. M means multiple meetings in either reading, D means disjoint line spans and MD means both. These are readings of the source. They do not certify historical matches. Keep the earlier [125-record lookup](receipts/argument-addresses.csv) and [stage gaps](receipts/argument-gaps.csv) attached to the original 310 stages. No correspondence to a new stage is assumed by line overlap.

## Historical and mathematical checks

[The status table](receipts/reading-status.csv) extends the original ledger by two columns. For operations the only optional change is A19. For wider and junction rows the gap column retains the old definition. The withdrawn row has no grade. The [application checker](reading-pins.py) compares [file and span hashes](receipts/reading-pins.csv) and validates dates and version fields for eight assessments. It also compares all three archived paper files with the hashes in their individual provenance records. For these papers the date is the archival retrieval date. The exact version and numbered source lines identify the theorem and its use. Page numbers were not inferred. Author credit, independence and mathematical interpretation require separate review.

[The loss tests](loss-nineteen.py) use rational bounds on logarithms. [The scalar tests](scale-nineteen.py) substitute into the original inequalities and check the finite denominator certificate. [The kernel tests](kummer-nineteen.py) cover 910 inclusion models, 8,125 pairing models, 234 dyadic comparisons, 2,940 exterior sums and the two traces in the Sage example. They test the arithmetic, not the Galois or geometric hypotheses of the paper. No solver, Sage or Magma run is claimed. [Back to the results](two-readings.md).
