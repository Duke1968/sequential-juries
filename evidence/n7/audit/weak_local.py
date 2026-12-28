"""Independent fixed-top checks, including the two exact threshold branches."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import combinations,product
from pathlib import Path
import json
import sys
import zipfile
import sympy as sp

N=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(N/'audit'))
from ratio_assembly import tree,value,SHA
from state_enclosure import bounds,S

SEEDS={'3456210','2456310','2356410','3456120','3465210','3564210','4563210','3465120'}
H=Q(1,2)


def eq(x,y):assert sp.cancel(x-y)==0


def identities():
    v,h,b,w,pi,j,L,k,a,u,d=sp.symbols('v h b w pi j L k a u d')
    D=lambda v,h:2+v*(h-v)
    K=lambda v,h:(h+v)/D(v,h)
    P=lambda v,h:(h+v)*D(v,h)/(4*h)
    G=(h-v)**2/(4*h)
    eq(sp.diff(K(v,h),v),(2+2*v*v-(h-v)**2)/D(v,h)**2)
    eq((H-sp.diff(K(v,h),v))*D(v,h)**2,h*h-3*v*v+v*v*(h-v)**2/2)
    eq(sp.diff(K(v,h),h),2*(1-v*v)/D(v,h)**2)
    eq(sp.diff(P(v,h),v),(2+h*h-3*v*v)/(4*h))
    eq(sp.diff(P(v,h),h),-v*(2-h*h-v*v)/(4*h*h))
    eq(sp.diff(G,h),(1-v*v/h**2)/4)
    eq(sp.diff(G,v),-(1-v/h)/2)
    eq(sum(P(i*v,h)*K(i*v,h) for i in (1,-1)),h/2+v*v/(2*h))
    eq(sp.diff(P(v,h)*(K(v,h)-h/2),v),(h*(2-h*h)+4*v+3*h*v*v)/(8*h))
    eq(sp.diff((2+2*a)/(2+a/3)**2,a),(8-2*a)/(3*(2+a/3)**3))
    # Generic emerging dissent path, with arbitrary second-order curvature.
    m=b-L*w+k*w*w
    mass=(pi+j*w)*P(-m,b)
    bias=K(-m,b)
    eq(sp.diff(mass,w).subs(w,0),pi*L*2*(1-b*b)/(4*b))
    eq(sp.diff(bias,w).subs(w,0),L/(2*(1-b*b)))
    eq(sp.diff(mass*sp.diff(bias,w),w).subs(w,0),pi*L*L/(4*b))
    eq(sp.diff((pi+j*w)*(m-b)**2/(4*b),w,2).subs(w,0),pi*L*L/(2*b))
    # Scaled derivative with the minus branch inactive or active.
    frozen=2*a*u+2*L*(d-L*u)
    eq(frozen+2*L*(-d-L*u),(2*a-4*L*L)*u)
    eq(frozen-L*(d+L*u),(2*a-3*L*L)*u+L*d)
    return 'posterior slopes, tangent, path limits, positive-part derivative pieces'


def curvature():
    beta=lambda z:Q(3,4)-z*z/4+z**4/16
    t=Q(9,16)
    assert (2+2*t)/(2+t/3)**2<Q(2,3)
    assert Q(3,2)*Q(9,4)/8==Q(27,64)
    assert H**3*Q(2,3)==Q(1,12)
    margins=[]
    for z,A,D in [(Q(3,4),Q(3,8),Q(2)),(Q(1),Q(8,25),Q(55,32))]:
        assert 16*beta(z)**3/27>A*A
        assert 2*A>D/8
        for L in (Q(0),Q(1,12)):
            g=A*A-L*L-D*L/4-max(0,D/8-L/2)*A
            assert g>0
            margins.append(g)
    assert Q(1,64)-Q(3,4)*H*Q(1,8)**2==Q(5,512)
    assert Q(9,1024)-H*Q(1,16)**2/4==Q(17,2048)
    assert Q(3,8)*Q(1,64)==Q(24,4096)
    return [str(m) for m in margins]


def K(v,h):return (h+v)/(2+v*(h-v))
def P(v,h):return (h+v)*(2+v*(h-v))/(4*h)
def g(h,v):return max(0,h-v)**2/(4*h)


def strong_paths(w,x,y,z):
    # w denotes a positive first vote. Propagate only the next three active voters.
    paths={'':(Q(1),w/2)}
    for h in (x,y,z):
        after={}
        for name,(p,v) in paths.items():
            assert abs(v)<h
            for i,sign in ((1,'+'),(-1,'-')):
                after[name+sign]=(p*P(i*v,h),i*K(i*v,h))
        paths=after
    assert sum(p for p,v in paths.values())==1
    return paths


def score(w,T,p,q,unanimity):
    x,y,z,b=T
    seq=(w,x,y,z,b,p,q)
    assert 0<min(w,p,q)<=max(w,p,q)<min(T) and 0<q<=p
    # Dummy ranks allow equal suffix abilities in analytic interpolation.
    o='0123456'
    done,live=tree(seq,o[:5])
    fixed=done+sum(max(a,b) for a,b,k in live)
    paths=strong_paths(w,x,y,z)
    M=sum(m*v*v for m,v in paths.values())
    lost=sum(m*(abs(v)-b)**2 for s,(m,v) in paths.items() if s=='+++' or abs(v)>=b)
    assert fixed==H+(b*b+M-lost)/(4*b)
    if unanimity:
        name='---'
        sign=1
        assert all(abs(v)<b for s,(m,v) in paths.items() if s not in ['---','+++'])
    else:
        name='+--'
        sign=-1
        assert -paths[name][1]<b<paths['-++'][1]
    m,r=paths[name]
    assert r<0
    gain=Q(0)
    branch='copy5'
    if -r<b:
        R=m*P(r,b)
        v=K(r,b)
        branch='copy6'
        if v<p:
            gain=R*(g(p,v)+P(sign*v,p)*g(q,K(sign*v,p)))
            branch='active'
    full=value(seq,o)
    assert full==fixed+gain
    return full,fixed,branch


def samples(unanimity):
    base=(1,3,5,7,8,9,10,11) if unanimity else (1,3,5,7,10,11)
    triples=[tuple(Q(n,12) for n in row) for row in combinations(base,3)]
    if unanimity:
        triples+=[tuple(Q(n,d) for n in row) for row,d in
                  [((106,118,125),2629),((59,64,81),2871)]]
    patterns=[(1,4,7),(1,10**5,10**6),(999998,999999,1000000)]
    if not unanimity:patterns.append((1,2,10**7))
    for j,(x,y,z) in enumerate(triples):
        r=K(-x/2,y)
        b=K(K(x/2,y) if unanimity else r,z)
        T=(x,y,z,b)
        assert len(set(T))==4
        paths=strong_paths(Q(0),x,y,z)
        hits={s for s,(p,v) in paths.items() if abs(v)==b}
        assert hits==({'+++','---'} if unanimity else {'+--','-++'})
        h0=H+sum(m*(abs(v)/2+g(b,abs(v))) for m,v in paths.values())
        for pat in patterns:
            low=tuple(Q(i,pat[-1]*10**9) for i in pat)
            scan=unanimity and (j>=56 or (j%8==0 and pat==(1,4,7)))
            yield low,T,h0,scan


def examples():
    out=[]
    for same in (True,False):
        total=0
        cases=Counter()
        for low,T,h0,scan in samples(same):
            b=T[-1]
            e=low[-1]
            vals=[]
            for w in low:
                p,q=(h for h in low[::-1] if h!=w)
                v,H5,label=score(w,T,p,q,same)
                cases[label]+=1
                if not same:assert 2048*b*(H5-h0)>=9*w*w
                vals.append(v)
            for w,r in zip(low[:2],vals[:2]):
                assert (vals[-1]-r)*b*(1024 if same else 4096)>(1 if same else 8)*e*(e-w)
                total+=1
        assert total==(348 if same else 160)
        if not same:assert cases==Counter(active=220,copy6=20)
        out.append((total,dict(cases)))
    return out


def moving():
    x,y,z=Q(1,5),Q(7,10),Q(3,4)
    U=K(K(x/2,y),z)
    assert x<U<y
    count=Counter()
    for u,e in product([Q(1,10**4),Q(1,2),Q(999999,10**6),Q(1)],[Q(1,10**4),Q(1,10**7)]):
        w=e*u
        d=strong_paths(w,x,y,z)
        assert -d['---'][1]<U<d['+++'][1]
        for b in (U-e/10,-d['---'][1],U,d['+++'][1],U+e/10):
            for p,q in [(e,e*e),(e,e/2),(e,e-e*e),(w,w*w)]:
                _,_,label=score(w,(x,y,z,b),p,q,True)
                count[label]+=1
    assert all(count[s]>0 for s in ['copy5','copy6','active'])
    return dict(count)


def global_examples():
    n=refine=0
    for low,T,h0,scan in samples(True):
        if not scan:continue
        a=low+tuple(sorted(T))
        box=bounds(a)
        assert len(box)==5040
        floor=max(l for l,h in box.values())
        cand={o:value(a,o) for o,(l,h) in box.items() if h>=floor}
        assert all(box[o][0]<=v*S<=box[o][1] for o,v in cand.items())
        top=max(cand.values())
        assert any(o in SEEDS and v==top for o,v in cand.items())
        refine+=len(cand)
        n+=1
    assert n==13
    return n,refine


def receipts(path):
    def digest(p):
        with p.open('rb') as f:return file_digest(f,'sha256').hexdigest()
    files=['weak_threshold/'+s for s in ('README.md','nonunanimous.md','curvature.md',
                                        'expansion.md','check.py','nonunanimous.py','uniform.md')]
    files+=['weak_search/boundary.md','weak_search/insertion.md','five_last/last.cpp','five_last/last.md',
            'core/exact.py','core/select_order.py']
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for fn in files:
            with z.open('n7/'+fn) as f:assert digest(N/fn)==file_digest(f,'sha256').hexdigest()
    for name,items in [('check',['348 strict threshold exchanges','13 full scans']),
                       ('nonunanimous',['160 opener exchanges','220 active and 20 copying'])]:
        folder=path/'pyextra01'/('weak_threshold--'+name)
        with (folder/'result.json').open() as f:r=json.load(f)
        driver='n7/weak_threshold/'+name+'.py'
        assert r['source_sha256']==SHA and r['driver_sha256']==digest(N.parent/driver)
        assert r['exit_code']==0 and r['command'].endswith(' -B '+driver)
        assert r['log_sha256']==digest(folder/'replay.log')
        with (folder/'replay.log').open() as f:
            lines=[]
            for line in f:
                assert '[FAIL]' not in line
                if line.startswith('[PASS]'):lines.append(line.strip())
        assert lines==r['evidence'] and len(lines)==1 and all(x in lines[0] for x in items)
    return len(files),'baseline sources and two fresh pyextra01 logs'


if __name__=='__main__':
    stage='assertions'
    try:
        if not __debug__:raise RuntimeError
        checks=(identities,curvature,examples,moving)
        if '--global' in sys.argv[1:]:checks+=(global_examples,)
        for f in checks:
            stage=f.__name__
            print('[PASS]',stage,f(),flush=True)
        folders=[v for v in sys.argv[1:] if v!='--global']
        if folders:
            stage='receipts'
            print('[PASS]',stage,receipts(Path(folders[0])))
    except Exception as exc:
        import traceback
        print('[FAIL]',stage,type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
