"""Independent finite verifier. Run after restoring Evidence Archive.zip."""
from pathlib import Path
import json, math, itertools, sys

BASE=Path(__file__).resolve().parent
DATA=Path(sys.argv[1]) if len(sys.argv)>1 else BASE/'Extracted Evidence'/'workspace'/'Three-Node-Verification.json'
def factors(n):
    out=[];q=2
    while q*q<=n:
        if n%q==0:
            out.append(q)
            while n%q==0:n//=q
        q+=1
    if n>1:out.append(n)
    return out
def merge(a,m,b,n):
    g=math.gcd(m,n)
    if (b-a)%g:return None
    v=n//g
    k=0 if v==1 else ((b-a)//g*pow(m//g,-1,v))%v
    return (a+m*k)%math.lcm(m,n)
def intersection(states,m,phases,n):
    g=math.gcd(m,n);buckets={}
    for b in phases:buckets.setdefault(b%g,[]).append(b)
    return sorted({merge(a,m,b,n) for a in states for b in buckets.get(a%g,[])}),math.lcm(m,n)
def full_phases(primes):
    states=[0];period=1
    for p in primes:
        assert p>5 and factors(p)==[p],('not prime',p)
        assert all(pow(10,(p-1)//q,p)!=1 for q in factors(p-1)),('not full reptend',p)
        r=1;phases=[]
        for t in range(p-1):
            if (p+r)%3==0:phases.append(t)
            r=(10*r)%p
        assert r==1
        states,period=intersection(states,period,phases,p-1)
    return states,period
data=json.loads(DATA.read_text(encoding='utf-8'))
results={}
for name,node in data['nodes'].items():
    states,period=full_phases(node['primes'])
    assert period==node['period']
    assert states==[row['tick'] for row in node['rows']],(name,states)
    for row in node['rows']:
        values=[p+pow(10,row['tick'],p) for p in node['primes']]
        assert values==row['values']
        assert all(v%3==0 for v in values)
        assert ''.join(str(int(v%6==0)) for v in values)==row['bits']
    results[name]={'period':period,'exhaustively_merged_states':states,'status':'pass'}
for label,clock in data['three_node_clocks'].items():
    names=[str(p)+('core' if label=='core' else 'extended') for p in (7,17,23)]
    for mode in ('aligned','zero_offset'):
        states=[0];period=1
        offsets=clock['offsets'] if mode=='aligned' else [0]*3
        for name,offset in zip(names,offsets):
            node=data['nodes'][name];n=node['period']
            phases=[(row['tick']-offset)%n for row in node['rows']]
            states,period=intersection(states,period,phases,n)
        expected=clock[mode]
        assert period==expected['period']
        assert states==[s['tick'] for s in expected['states']],(label,mode,states)
        results[label+'_'+mode]={'period':period,'states':states,'status':'pass'}
output={'scope':'Independent primality/order checks, exhaustive component Hit/CRT intersection, row readings and four coupled-clock comparisons. No million-prime discovery scan or source benchmark rerun.','checks':results}
(BASE/'Dossier-check-results.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
print(json.dumps(output,indent=2))
