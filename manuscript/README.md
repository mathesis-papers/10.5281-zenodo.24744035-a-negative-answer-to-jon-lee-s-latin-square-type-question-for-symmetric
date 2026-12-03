# A negative answer to Jon Lee’s Latin-square-type question for symmetric rank-threshold graphs

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0) or run
`pdflatex note.tex` twice. The bibliography is included in the TeX file.

Run `python3 check_valency.py` (Python 3.10 or later) to recompute the two
residue polynomials and the small-field residues by exact arithmetic. The
program compares numerical rank counts with Schmidt’s Proposition 2.4,
enumerates the fixed binary matrices for the simultaneous row and column
permutation, and tests the dimension-class congruence for k=1 through 8 at
13 field sizes in each dimension. It requires only Python’s standard library.

`LeePositiveLatinSquareType.result` in the [pinned Lean file](https://github.com/the-omega-institute/trureturing/blob/554e19d491d87774956c669584fdd4bc32d5b08b/D5/S3/Combinatorics/SpectralGraph/LeePositiveLatinSquareType.lean#L393)
proves the negative answer to the universal positive-type statement via
the binary dimension-seven witness. The all-field result in dimensions
seven and eight and the general congruence are written proofs in Theorems 1
and 2. The source text is CC BY 4.0.
