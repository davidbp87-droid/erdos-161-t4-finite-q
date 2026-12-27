# Adversarial audit

1. Averaging argument: red-density of X is the average over m-subsets Y of
   X of red-density of Y (each 4-subset of X lies in equally many Y), so
   min over |X|>=m equals min over |X|=m for each colour; min of the two
   colours likewise. verify.py does not rely on it: it enumerates all X.
2. Exactness: only parity-bound cells claimed exact; witness + parity
   argument is a complete certificate. Interval cells explicitly open;
   solver timeouts/annealing failures are not evidence of unsatisfiability
   and are not presented as such.
3. Convention: at-least alpha, 0<alpha<1/2. Strict "more than" or alpha=0
   would change F; not claimed.
4. Witness integrity: verify.py checks distinct valid 4-subsets, exact
   Fraction arithmetic, all X; negative control flips an edge.
5. Novelty: dated negative searches; t=3 EPAD work and t>=4 preprint
   declared; no priority claim.
6. Solver trust: none for claimed values (witnesses verified directly);
   solvers only searched.
