# Rebuild Edition 16 in Codex Cloud

The manuscript and evidence archive were frozen separately from the GitHub evidence code. The rebuild requires the authorized `Edition-16-complete.zip` and a detached repository checkout at `ebf0108750a35c3ab90ab6f613a320d9ef351695` from draft PR #4. The ZIP has SHA-256 `3924c9b1e4b0186642816203cf44f0c914a7483f5e383a62010b0cc7208fe655`. Use the private copy supplied by the project owner.

From the repository checkout, fetch and verify the PR before switching the evidence worktree. Run these shell commands once from a clean directory next to the checkout.

```bash
git -C Riemann-Hypothesis-a-Human-Centric-Proof-Analysis fetch origin refs/pull/4/head
test "$(git -C Riemann-Hypothesis-a-Human-Centric-Proof-Analysis rev-parse FETCH_HEAD)" = ebf0108750a35c3ab90ab6f613a320d9ef351695
git -C Riemann-Hypothesis-a-Human-Centric-Proof-Analysis worktree add --detach ../edition16-evidence ebf0108750a35c3ab90ab6f613a320d9ef351695
```

Use Python 3.11 or later with `pypdf` installed, plus Tectonic. The Tectonic bundle must be available either in its cache or through the environment's permitted network. Save this migration branch in a separate checkout or retrieve its script at the pinned migration commit.

```bash
python3 rebuild_edition16.py Edition-16-complete.zip edition16-build edition16-evidence
```

This verifies the checksums at both archive levels, runs the GitHub and source-bundle test suites, regenerates the four historical outputs, rebuilds the PDF and compares the normalized extracted text of all 82 pages. The report is `edition16-build/cloud-build-receipt.json`. It records file and build verification. The original theorem proof and the editorial classifications have their own verification scope.

Keep recovery databases, private material, and large workspace artifacts in the project's private archive. Supply a checksum manifest with the part files and restore them to a separate directory.

## Compile the build-only source from GitHub

This branch also carries the frozen compact LaTeX archive. It contains `main.tex` and ten vector figures. The 82 expected page-text hashes were generated with pypdf 6.21.4 from the frozen PDF.

```bash
python3 manuscript/cloud/build_compact.py ../edition16-evidence ../edition16-cloud-build
```

The receipt is `../edition16-cloud-build/build-receipt.json`. The full archive, review materials and working tree remain in private storage.
