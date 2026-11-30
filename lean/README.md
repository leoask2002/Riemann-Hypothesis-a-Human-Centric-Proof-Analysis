# Lean sources and formal checks

| Edition | Exact source | How to use it |
| --- | --- | --- |
| Alpöge–Claude original | [40e56bab](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) | `lean/original` contains the entire 175,187-file source tree, the Lean 4.33.1 toolchain pin, Lake configuration and manifest. Mathlib is pinned at `0df444a360eaa60ab8c11dca51a86af692955474`. The five public statements are in `src/Main.lean`; inspect `src/Statements.lean` for their domains and exceptions. |
| Sernau rewrite | [72fead10](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) | `lean/shorter-editions/grh` and `grh-compact` are separate Lake projects with their own statements, toolchains, guides and tests. Keep the selected edition when citing a declaration. |
| Reading examples | [ReadingExamples.lean](ReadingExamples.lean) | Three standalone Lean lemmas isolate window, common-host and separate-witness reasoning. They compile with core Lean 4.33.1. |

## Obtain and check the code

From the root of a Git clone, run `git submodule update --init --depth 1` and inspect `git submodule status`. For just the original use `git submodule update --init --depth 1 -- lean/original`. A case-sensitive filesystem is preferable for large formal libraries. On Windows with long-path restrictions use Git's `-c core.longpaths=true` option or a Linux checkout.

The author released the original as fourteen parts. There is a second way to authenticate its content independently of the Git checkout:

```sh
python analysis/extract_inputs.py source
python scripts/verify_lean_sources.py analysis/data
```

The checker authenticates all parts and the concatenated stream, reads every member, computes Git blob and directory-tree identifiers, and compares the result with the complete original revision’s root tree `e517b335d21898fd2506ad538a1e1775c0aaa4e4`. It also checks the exact physical source-line count. [Archive provenance in the project audit](../backwards-audit/scope.md)

## Three levels of verification

1. **Logical reading examples.** With Elan, run `lean +leanprover/lean4:v4.33.1 lean/ReadingExamples.lean` from the repository root. With the standalone 4.33.1 binary, omit the toolchain selector.
2. **Independent published verification.** `python scripts/check_endpoints.py --log verification/upstream-audit.log` parses the five per-theorem axiom lists. The original verifier reports compilation, independent sandbox rebuild, statement comparison, and kernel replay. The linked upstream logs give the verifier, resource use and exact scope. [Verification record](https://math.mit.edu/~drew/grh/)
3. **Fresh build on a suitably provisioned machine.** Initialize the original submodule and install Elan with access to the pinned release and package dependencies. From the original Lake project, `lake exe cache get` can obtain Mathlib’s cache. Return to this repository root and run `python scripts/check_endpoints.py --build`. It checks the tracked source pin, builds `Main`, elaborates the five target type annotations and enforces the three permitted axioms for each. For an independent kernel reimplementation, follow the upstream comparator/nanoda runbook and hashes. Ordinary CI runs our reading examples and evidence checks. The complete original build is a separate resource-intensive job.

For either Sernau project, enter its directory, run `lake exe cache get`, `lake build`, and `lake env lean scripts/PrintAxioms.lean` as specified upstream. The two formalizations have different Lean toolchains. [Rewrite’s build instructions and credit](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)
