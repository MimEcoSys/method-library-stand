import json,glob,sys
from collections import defaultdict
K=['К1','К2','К3','К4','К5','К6']
def grp(name):
    for g in ('card034','card035','trial-v1b','trial-v1c','trial-v1-','trial-v2'):
        if g in name: return {'trial-v1c':'v1b','trial-v1b':'v1b','trial-v1-':'v1a','trial-v2':'v2','card034':'0.3.4','card035':'0.3.5'}[g]
def vd(v,k): return v.get('criteria',{}).get(k,{}).get('verdict','?') if isinstance(v,dict) else '?'
for d in sys.argv[1:]:
    print('==',d)
    T=defaultdict(lambda: defaultdict(lambda:[0,0,0])); P=defaultdict(lambda:[0,0,0]); N=defaultdict(int)
    flips=defaultdict(list)
    for f in sorted(glob.glob(d+'/*.json')):
        r=json.load(open(f)); g=grp(f.split('/')[-1]); N[g]+=1
        vs=[r['old_verdict']]+r['new_verdicts']
        for i,v in enumerate(vs):
            for k in K: T[g][k][i]+= vd(v,k)=='прошло'
            P[g][i]+= v.get('result')=='пройден'
        for k in K:
            o=vd(vs[0],k); n=[vd(v,k) for v in vs[1:]]
            if any(x!=o for x in n): flips[k].append((f.split('--')[-1].replace('.rescore.json','').replace('S1-cloud-needed-',''),o,n))
    for g in N:
        print(g,N[g],' '.join(f"{k}:{'/'.join(map(str,T[g][k]))}" for k in K),'pass:', '/'.join(map(str,P[g])))
    for k in K:
        for x in flips[k]: print('  flip',k,x)
