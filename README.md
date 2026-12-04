# A negative answer to Jon Lee's Latin-square-type question for symmetric rank-threshold graphs

**Authors:** Haobo Ma, Wenlin Zhang

Jon Lee leaves open in Section 6.3 (arXiv:2611.12780v1, p. 34) whether the relation of rank at least the specified threshold is always of Latin-square type; the answer is no in both dimension classes. In dimensions seven and eight the rank-at-least-five graphs fail the positive Latin-square-type valency condition over every finite field. More generally, in dimensions 4k-1 and 4k with k even and threshold 2k+1, a common valency congruence modulo q+1 gives an obstruction for all but finitely many field sizes in each dimension.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24744036](https://doi.org/10.5281/zenodo.24744036)
- Concept DOI: [https://doi.org/10.5281/zenodo.24744035](https://doi.org/10.5281/zenodo.24744035)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [lee-2026-symmetric-rank-threshold-latin-square-type](https://mathesis-omega-research.apps.chrono-ai.fun/papers/lee-2026-symmetric-rank-threshold-latin-square-type?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A negative answer to Jon Lee's Latin-square-type question for symmetric rank-threshold graphs. Mathesis, version 2. https://doi.org/10.5281/zenodo.24744036

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/554e19d491d87774956c669584fdd4bc32d5b08b/D5/S3/Combinatorics/SpectralGraph/LeePositiveLatinSquareType.lean#L393) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/554e19d491d87774956c669584fdd4bc32d5b08b/D5/S3/Combinatorics/SpectralGraph/LeePositiveLatinSquareType.lean#L393) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/554e19d491d87774956c669584fdd4bc32d5b08b/D5/S3/Combinatorics/SpectralGraph/LeePositiveLatinSquareType.lean#L393) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
