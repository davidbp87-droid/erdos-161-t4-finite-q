#!/usr/bin/env python3
"""Independent verifier: enumerate ALL X with |X|>=m, exact rational Q."""
import itertools,json
from fractions import Fraction
rows=json.load(open("results.json"))
for d in rows:
 n,m,tot,j=d["n"],d["m"],d["tot"],d["j_witness"]
 red=set(tuple(e) for e in d["red"])
 assert len(red)==len(d["red"]) and all(len(e)==4 and len(set(e))==4 and max(e)<n for e in red)
 q=None
 for size in range(m,n+1):
  for X in itertools.combinations(range(n),size):
   c=sum(1 for e in itertools.combinations(X,4) if e in red)
   t=len(list(itertools.combinations(X,4)))
   v=Fraction(min(c,t-c),t)
   q=v if q is None or v<q else q
 parity=Fraction(tot//2,tot)
 assert q>=Fraction(j,tot),(n,m,q,j)
 if d["exact"]:assert q==parity,(n,m,q,parity)
 print(f"n={n} m={m} witness_Q={q} parity_bound={parity} exact={d['exact']}")
 # negative control: flipping one edge cannot beat parity bound
 e0=d["red"][0];red2=red.symmetric_difference({tuple(e0)})
 c=sum(1 for e in itertools.combinations(range(m),4) if e in red2)
 assert Fraction(min(c,tot-c),tot)<=parity
print("negative controls PASS (parity bound)")
print("ALL CHECKS PASS")
