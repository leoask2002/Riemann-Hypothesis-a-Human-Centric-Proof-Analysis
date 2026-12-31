# The 25 declarations nearest the five exports

[Reader A](reader-a.md) and [reader B](reader-b.md) agree on the role and scope of all 25 named declarations. A third reading checked the [crosswalk](endpoints.csv) against 200 source lines in seven files at [40e56ba](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005/src). These are seven predicate definitions, ten mathematical proofs, three applications or packaging steps and five exports. Agreement concerns the source reading. It does not constitute independent historical review, a blind discovery of the list or a new kernel run.

All five endpoints take **H** as given through [`allChi` at line 7](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Supplements/Kernels/MainTheorems.lean#L7). For each character χ at a nonzero level and σ = Re(s) > ½, H gives nonvanishing if χ ≠ 1 or s ≠ 1. The 25 exclude both this common input and its type. Write t = 1−s and Z for the zeta statement with 1 and negative even integers excluded.

- Both zeta exports use `rhOfAll`. The library [RH definition](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186) and Z accept the same proof.
- `claimAll.2.1` selects the all-character strip proof. Its left branch descends to the conductor before reflection. The primitive export reflects at the original level. Each proof excludes a zero gamma denominator at s and uses `zero_div` at t. Neither needs a second gamma estimate.
- `Claim.zeta` uses `Claim.strip` and supplies the third component of `claimAll`. The projection skips that component. A declaration can therefore occur in the dependency closure without supplying the selected mathematical conclusion.

## A discrepancy caused by a shared helper

The [folded graph](../../backwards-audit/scope.md) and [Shore v0.2.1](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/docs/dataset.md) agree on the export masks of **24 of 25** named constants. Bits 1, 2, 4, 8 and 16 follow the five exports in source order. Masks record reachability, including references in types.

| Folded ID | Named constant | Folded mask | Named mask | Shared helper IDs and masks |
|---|---|---:|---:|---|
| 1063432 | RiemannZetaZerosOnLine | 30 | 2 | 1484705 has 30 |
| 514613 | Claim.HalfPlane | 8 | 8 | 1484711 has 8 |
| 719874 | Formalism.VW.rh_of_right | 3 | 3 | 55450 and 55451 each have 3 |

Only `riemannZeta_eq_zero_re` refers directly to the named definition 1484706, in its type. All four propositions in [Statements.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3-L16) refer by value to `RiemannZetaZerosOnLine._proof_1`. Its references concern natural-number arithmetic and `Nat.AtLeastTwo`. Folding that helper into its owner reproduces 2 | 4 | 8 | 16 = 30. The three L-function statements share the helper without invoking Z. Taking the bitwise union of each named mask with its helpers recovers all 25 folded masks in this sample.

## Recheck the comparison

The CSV retains the folded ID, `mask` and start `line`. Spans are inclusive. `consumer_ids` and `consumer_lines` are parallel space-separated lists of direct project users and their use sites. They include elaborated references. Exports have no further consumer here. The Shore type and value columns use folded IDs for those same users, giving 11 type and 23 value references across 29 distinct pairs. `shared_helpers` uses Shore ID/mask pairs. Operation tags are links to the [historical reading](endpoint-history.md), including repeated uses and partial analogies.

Run these DuckDB queries beside the CSV and the [release Parquet files](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1). Shore edges point from consumer to prerequisite. Compare the original IDs and masks separately to the two declaration shards in the [backwards archive](../../backwards-audit/rh-backwards-audit.zip).

```sql
SELECT p.id, p.mask, max(c.thm_mask) FILTER (WHERE c.name = p.name) AS named,
       bit_or(c.thm_mask) AS folded
FROM 'endpoints.csv' p JOIN 'constants.parquet' c ON c.decl = p.name
GROUP BY p.id, p.mask HAVING named <> p.mask OR folded <> p.mask;

SELECT src, via, dst FROM 'edges.parquet'
WHERE dst_id IN (1484705, 1484706) OR src_id = 1484705
ORDER BY dst, src;
```
