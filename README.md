# Erdős #161, t=4 — exact finite Q values for n=9 (m>=6) and n=10 (m>=7) (partial)

**Status: finite partial result only.** Erdős Problem #161 (prize $500)
asks about jumps in `F^(t)(n,alpha)`, the least `m` such that the
4-subsets (here t=4) of an n-set can be 2-coloured with every
`X`, `|X|>=m`, containing at least `alpha*C(|X|,4)` subsets of each colour.
This package does **not** solve it and is **not prize-eligible**. The t=3
case is settled in the literature (Conlon–Fox–Sudakov) and a Nov 2026
preprint (arXiv:2611.33108, unrefereed) claims the asymptotic t>=4 answer;
neither gives the finite values below.

Define `Q_m(n) = max_colouring min_{|X|>=m} min(red(X),blue(X))/C(|X|,4)`.
Density of a larger X is the average of densities of its m-subsets, so the
minimum is attained at `|X|=m`; hence `Q_m` is a multiple of `1/C(m,4)` and
`Q_m <= floor(C(m,4)/2)/C(m,4)` (parity bound). For `0<alpha<1/2`,
`F^(4)(n,alpha) = min{m : Q_m(n) >= alpha}` (at-least convention; the
alpha=0 endpoint is excluded).

## Results (witnesses in results.json, verified over all |X|>=m)

| n | m=5 | m=6 | m=7 | m=8 | m=9 | m=10 |
|---|---|---|---|---|---|---|
| 9 | [1/5, 2/5] | **7/15 exact** | **17/35 exact** | **1/2 exact** | **1/2 exact** | — |
| 10 | [1/5, 2/5] | [2/5, 7/15] | **17/35 exact** | **1/2 exact** | **1/2 exact** | **1/2 exact** |

Exact entries attain the parity bound, so the explicit colouring alone
proves exactness — no solver trust. Interval entries give an explicit
witness for the lower end; the upper end is the parity bound. Whether
`Q_5(9)=2/5` or `Q_6(10)=7/15` is **open here**: SAT
(sequential-counter and direct encodings, Kissat, 600s limits), ILP
(HiGHS, 120–240s) and simulated annealing (30 seeds; best penalties 6 and 26 resp.) neither found witnesses nor proved unsatisfiability. No
exactness is claimed for those cells.

Consequences for the step function (0<alpha<1/2): for n=9,
`F=6` on `(2/5,7/15]`, `F=7` on `(7/15,17/35]`, `F=8` on `(17/35,1/2)`;
for n=10, `F=7` on `(7/15,17/35]`, `F=8` on `(17/35,1/2)`. (For m<5, Q_m=0.)

## Method

Witnesses found by SAT (Kissat, sequential-counter cardinality encoding),
ILP feasibility (SciPy/HiGHS) and simulated annealing
(`search_anneal.py`, `search_ilp.py`, `direct_cnf.py` included); solvers
were used only to *find* colourings. `verify.py` independently enumerates
every `X` with `|X|>=m` in exact rational arithmetic and checks each
witness, plus parity-bound negative controls. `./run.sh` passes.
Prior own work declared: the author's Dec 2026 audit of arXiv:2611.33108
and exact n=t+3=7 regime (unpublished) and n=8 values Q=2/5,7/15,17/35
(m=5,6,7) computed earlier; this package extends to n=9,10.

## Prior state / novelty checks (27 December 2026)

- EPAD December 2026 #161 submissions (e.g. 7whgfz, a69xy8, suupaf,
  fq74c6) concern triples t=3: whole function 7<=n<=11 and exact
  near-1/2 jumps. No t=4, n=9–10 table was located. EPAD working report
  /report/161 (July 2026) covers n=t+2-type regimes and definitions.
- Web/Zenodo/DataCite searches on 2026-12-27 for Erdős 161 `F^(4)` finite
  values located no such table; OEIS searches by description/terms found
  no sequence for `Q_m^(4)(n)` (no sequence was matched, so no b-file/Links
  check applies). Dated negative searches, not priority proofs.
- Declared prior theory: Conlon–Fox–Sudakov (t=3), Erdős–Spencer lower
  bound, Mubayi arXiv:2611.33108 claim for t>=4 asymptotics.

## Limitations

Finite n=9,10 only; the m=5 cells and Q_6(10) are intervals, not exact; no asymptotic
or jump conclusion; at-least convention for alpha in (0,1/2) only.

## Correction / reviewer note (Erdős Problem a Day review, 2026-12-27, submission b8eft9: VERIFIED)

The colourings and exact entries above stand, but two corrections apply.
First, this is **not new**: the same table appeared in an earlier reader
submission (https://erdosproblemaday.com/submission/b8jt4u), as the
reviewer notes (2026-12-27); any novelty wording above is withdrawn and
this package stands only as a recomputation/confirmation. Second, the
three cells left open above are settled by the reviewer (2026-12-27):
Q_5(9) = Q_5(10) = 1/5 and Q_6(10) = 2/5, so our own witnesses for those
cells were already optimal. These settled values are the reviewer's,
cited here, not proved by the searches in this repository. With them,
the step-function consequences extend to F=6 on (1/5,7/15] for n=9, and
F=6 on (1/5,2/5], F=7 on (2/5,17/35] for n=10 (reviewer values used).
Still finite/partial, not a complete solution, no prize.
