"""Reconstruct small_open and the two older weakfive tie certificates from signal integrals."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from hashlib import sha256
from importlib.util import spec_from_file_location, module_from_spec
from sys import modules
from replay import BASE,sha

def require(ok,why):
    if not ok:raise ValueError(why)

zero,one=F(0),F(1)
def branches(v,h,t):
    if abs(v)>=h:
        return [(one,v)]
    r=v/h
    cov=h*(1-r*r)/4
    # Integrate the marginal density and signed difference over each signal interval.
    masses=[]
    for sign in [1,-1]:
        length=(1+sign*r)/2
        prob=length+sign*t*v*cov
        require(prob>0,'branch probability')
        masses.append((prob,(v*length+sign*cov)/prob))
    require(sum(w for w,_ in masses)==1 and sum(w*z for w,z in masses)==v,'mass conservation')
    return masses

@lru_cache(100000)
def final(v,seq,t):
    if not seq or v>=max(seq):return v
    h,*rest=seq
    if not rest:return (v*v+h*h)/(2*h)
    return sum(w*final(abs(z),tuple(rest),t) for w,z in branches(v,h,t))

@lru_cache(50000)
def moment(q,b,t):
    return sum(P*Q*s*s for P,r in branches(q/2,b,t) for Q,s in branches(r,one,t))

@lru_cache(100000)
def upper(prefix,c,suffix,t):
    v=prefix[0]/2
    return c*(2*final(v,prefix[1:]+(c,)+suffix,t)-c)

@lru_cache(4096)
def tiny(H,R):
    S=F(5,8)
    u=min(S,R)
    scores=[]
    for eyes,rest in (((u,u,u),(one,H,R)),((min(H,S),u,u),(one,R,R))):
        for a in set(permutations(eyes)):
            for b in set(permutations(rest)):
                if b[1]>=b[2]:
                    scores.append(upper(a,F(7,4),b,zero))
    return max(scores)

def split(rect,weights):
    sides=[(b-a)*k for (a,b),k in zip(rect,weights)]
    axis=sides.index(max(sides))
    a,b=rect[axis];m=(a+b)/2
    require(a<m<b,'split')
    return [rect[:axis]+(interval,)+rect[axis+1:] for interval in ((a,m),(m,b))]

def inspect(rect,kind):
    if kind=='small':
        (h,H),(r,R)=rect
        if r>H:return None
        h=max(h,r);R=min(R,H)
        beta=F(27,40)
        lower=(1+beta*h*h+beta*beta*r*r)/4
        return lower-tiny(H,R),((h,H),(r,R)),(1,1)
    (q,r),(b,B),(s,T)=rect
    joint=kind=='joint'
    b=max(b,F(5,8)-3*r/16,17*q/16 if joint else (1+7*q)/8)
    c=max(F(7,4),(4+2*b+17*q)/8 if joint else (6+17*q)/8)
    T=min(T,1/(c*c))
    if b>B or s>T:return None
    lower_box=((q,r),(b,B),(s,T))
    margin=zero
    if c>=F(3,2)+3*r/8:
        margin=moment(q,b,T)-upper((r,r,one),c,(B,r,r),s)
    return margin,lower_box,(2,1,1)

def independent(root,kind):
    todo=[(root,0)]
    seen=set();stats=Counter()
    slack=one
    while todo:
        box,depth=todo.pop()
        require(box not in seen,'duplicate interval')
        seen.add(box)
        answer=inspect(box,kind)
        if answer is None:
            stats['empty']+=1
            continue
        diff,trimmed,wt=answer
        if diff>0:
            slack=min(slack,diff)
            stats['depth']=max(depth,stats['depth'])
            stats['positive']+=1
        else:
            require(depth<40,'insufficient bound '+str(box))
            todo.extend((child,depth+1) for child in split(trimmed,wt))
    require(len(seen)==2*(stats['empty']+stats['positive'])-1,'coverage')
    return seen,stats,slack

def run_archived(file,kind,box):
    spec=spec_from_file_location(file.stem,file)
    mod=module_from_spec(spec)
    modules[file.stem]=mod
    spec.loader.exec_module(mod)
    visited=set()
    original=mod.visit
    if kind=='small':
        def visit(h,H,r,R,depth=0):
            rect=((h,H),(r,R))
            require(rect not in visited,'repeated source rectangle')
            visited.add(rect)
            return original(h,H,r,R,depth)
        args=sum(box,())
    else:
        def visit(rect,depth=0):
            rect=tuple(rect)
            require(rect not in visited,'repeated source box')
            visited.add(rect)
            return original(rect,depth)
        args=(box,)
    mod.visit=visit
    out=visit(*args)
    return visited,out

def gates():
    for t,slope in [(F(1,3),F(13,100)),(F(64,169),F(129,1000))]:
        require((3-t)*(1-t/4)/16-t*F(25,16)/32>slope>F(1,33),'second-coordinate slope')
    t=F(16,49)
    require((3-t+t*t/4)/4>F(27,40),'opening slope')
    q,b=F(5873,10000),F(9999,10000)
    c=(6+17*q)/8
    require(moment(q,b,t)-upper((q,q,one),c,(b,q,q),zero)<-F(3,1000),'cross-scale obstruction')
    print('[PASS] second-coordinate and opening slopes, exact obstruction to unlinked scale bounds',flush=True)

def main():
    require(__debug__,'assertions required for original sources')
    require(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','baseline')
    gates()
    tests=[
        ('small','n7/small_open/verify.py',(one,one),(77,20)),
        ('fourth','n7/weakfive/fourth_below.py',(F(10,17),one,F(16,49)),(413,15)),
        ('joint','n7/weakfive/joint.py',(F(16,17),one,F(16,49)),(6251,22))]
    with TemporaryDirectory() as td,ZipFile(BASE) as src:
        for kind,name,ends,expected in tests:
            box=tuple((zero,x) for x in ends)
            seen,stats,slack=independent(box,kind)
            file=Path(td)/Path(name).name
            file.write_bytes(src.read(name))
            original,out=run_archived(file,kind,box)
            require(original==seen,kind+' tree mismatch')
            require(out[:2]==expected==(stats['positive'],stats['depth']),kind+' totals')
            if kind=='small':require(slack==out[2]==F(209705331,6871947673600),'small opening slack')
            digest=sha256(repr(sorted(seen)).encode()).hexdigest()
            print('[PASS]',kind,len(seen),'nodes',stats['positive'],'accepted',stats['empty'],
                  'empty depth',stats['depth'],'tree',digest,flush=True)
            final.cache_clear()
            upper.cache_clear()

if __name__=='__main__':
    try:main()
    except (ValueError,AssertionError,ArithmeticError) as error:
        print('[FAIL]',str(error)[:200])
        raise SystemExit(1)
