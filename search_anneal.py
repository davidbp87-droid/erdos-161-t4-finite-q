import itertools,random,math,sys,json
def find(n,m,lo,hi,seeds=30,iters=300000):
 edges=list(itertools.combinations(range(n),4));ei={e:i for i,e in enumerate(edges)}
 subs=[[ei[e] for e in itertools.combinations(X,4)] for X in itertools.combinations(range(n),m)]
 inc=[[] for _ in edges]
 for si,s in enumerate(subs):
  for i in s:inc[i].append(si)
 def pen(c):return 0 if lo<=c<=hi else (lo-c if c<lo else c-hi)
 for seed in range(seeds):
  rng=random.Random(1000*seed+n*10+m);x=[rng.randint(0,1) for _ in edges]
  cnt=[sum(x[i] for i in s) for s in subs];cost=sum(pen(c) for c in cnt);best=cost
  for it in range(iters):
   if cost==0:break
   i=rng.randrange(len(edges));d=1 if x[i]==0 else -1
   delta=sum(pen(cnt[si]+d)-pen(cnt[si]) for si in inc[i])
   T=0.5*(1-it/iters)+0.01
   if delta<=0 or rng.random()<math.exp(-delta/T):
    x[i]^=1;cost+=delta
    for si in inc[i]:cnt[si]+=d
    best=min(best,cost)
  print(n,m,lo,hi,"seed",seed,"cost",cost,"best",best,flush=True)
  if cost==0:
   red=[list(edges[i]) for i,v in enumerate(x) if v]
   print("RESULT",json.dumps({"n":n,"m":m,"j":lo,"tot":hi+lo,"red":red}),flush=True)
   return red
 return None
if __name__=="__main__":
 for a in sys.argv[1:]:
  n,m,j=map(int,a.split(","));tot=len(list(itertools.combinations(range(m),4)))
  find(n,m,j,tot-j)
