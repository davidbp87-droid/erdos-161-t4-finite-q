import itertools,sys,json
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import lil_matrix
def feas(n,m,j,tl=120):
 edges=list(itertools.combinations(range(n),4));ei={e:i for i,e in enumerate(edges)}
 subs=list(itertools.combinations(range(n),m));tot=len(list(itertools.combinations(range(m),4)))
 A=lil_matrix((len(subs),len(edges)))
 for r,X in enumerate(subs):
  for e in itertools.combinations(X,4):A[r,ei[e]]=1
 lb=np.zeros(len(edges));ub=np.ones(len(edges));lb[0]=1
 res=milp(c=np.zeros(len(edges)),integrality=np.ones(len(edges)),bounds=Bounds(lb,ub),
  constraints=LinearConstraint(A.tocsr(),np.full(len(subs),j),np.full(len(subs),tot-j)),
  options={"time_limit":tl})
 print(n,m,j,tot,res.success,res.message,flush=True)
 if res.x is not None:
  red=[list(edges[i]) for i,v in enumerate(res.x) if v>.5]
  print("RESULT",json.dumps({"n":n,"m":m,"j":j,"tot":tot,"red":red}),flush=True)
  return red
for args in [tuple(map(int,a.split(","))) for a in sys.argv[1:]]:
 feas(*args)
