import itertools,sys
n,m,j=map(int,sys.argv[1:4]);tot=len(list(itertools.combinations(range(m),4)))
edges=list(itertools.combinations(range(n),4));ei={e:i+1 for i,e in enumerate(edges)}
clauses=[[1]]
for X in itertools.combinations(range(n),m):
 ids=[ei[e] for e in itertools.combinations(X,4)]
 for S in itertools.combinations(ids,tot-j+1):clauses.append([-x for x in S])
 for S in itertools.combinations(ids,j+1):clauses.append(list(S))
print(f"p cnf {len(edges)} {len(clauses)}")
for c in clauses:print(" ".join(map(str,c))+" 0")
