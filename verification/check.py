from collections import Counter
from itertools import product
from math import gcd

def cross(o,a,b):
    return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])

def hull(P):
    P=sorted(set(P))
    def scan(X):
        out=[]
        for p in X:
            while len(out)>=2 and cross(out[-2],out[-1],p)<=0:out.pop()
            out.append(p)
        return out[:-1]
    return scan(P)+scan(P[::-1])

def support(e):
    p={(0,0)}
    for j,s in enumerate(e):
        f=s*2**j
        p={(a+c,b+d) for a,b in p for c,d in [(0,0),(f,0),(0,f)]}
        assert len(p)==3**(j+1)
    return p

def walks(P):
    return {(a,b,1) for a,b in P}|{(-a,-b,-1) for a,b in P}|{(1,0,0),(-1,0,0)}

def conv(P,Q):
    out=Counter()
    for p,u in P.items():
        for q,v in Q.items():
            out[tuple(x+y for x,y in zip(p,q))] += u*v
    return out

def poly_check(H):
    parity={}
    for i,p in enumerate(H):
        q=H[(i+1)%len(H)]
        dx,dy=q[0]-p[0],q[1]-p[1]
        g=gcd(dx,dy)
        key=(dx//g,dy//g)
        key=min(key,(-key[0],-key[1]))
        parity.setdefault(key,[]).append(g)
    return parity

seq_checks=0; shape_checks=0
for r in range(2,7):
    ref=None
    invariants=set()
    for e in ((1,*t) for t in product((-1,1), repeat=r-1)):
        P=support(e)
        W=walks(P)
        assert len(W)==2*3**r+2 and (0,0,0) not in W
        assert W=={(-a,-b,-c) for a,b,c in W}
        Q=Counter((a-c,b-d) for a,b in P for c,d in P)
        if ref is None: ref=Q
        assert Q==ref
        H=hull(P)
        a=sum(2**i for i,x in enumerate(e) if x==1)
        b=2**r-1-a
        assert len(H)==(6 if b else 3)
        if b:
            ratios=poly_check(H)
            assert len(ratios)==3
            assert all(sorted(x)==sorted((a,b)) for x in ratios.values())
        assert tuple(sorted((a,b))) not in invariants
        invariants.add(tuple(sorted((a,b))))
        shape_checks+=1
    assert len(invariants)==2**(r-1)

for r,steps in [(2,10),(3,6)]:
    ref=None
    for t in product((-1,1), repeat=r-1):
        W=Counter(walks(support((1,*t))))
        dist=Counter({(0,0,0):1})
        seq=[]
        for _ in range(steps):
            dist=conv(dist,W)
            seq.append(dist[(0,0,0)])
        if ref is None: ref=seq
        assert seq==ref and seq[1]>0 and seq[2]>0
        seq_checks+=steps
    print(f'r={r}, exact return numerators: {ref}; denominator at time m: {(2*3**r+2)}^m')
print(f'{shape_checks} signed families checked for polynomial product, uniformity and slice geometry; {seq_checks} exact return values checked.')
