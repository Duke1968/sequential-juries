"""Checks for the one-suppressed-observation comparison. Python 3, stdlib."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance, abilities, root, joint

def observe(prefix):
    """No stopping, freeze the unanimous marker once a disagreement occurs."""
    states=[(Q(1),prefix[0]/2,True)]
    for h in prefix[1:]:
        children=[]
        for mass,v,same in states:
            if v>=h:
                children.append((mass,v,same))
            else:
                for z in (v,-v):
                    d=2+z*(h-z)
                    children.append((mass*(h+z)*d/(4*h),(h+z)/d,same and z==v))
        states=children
    return states

def terms(prefix):
    states=observe(prefix[:-1])
    h=prefix[-1]
    base=sum(p*v/2 for p,v,_ in states)
    g=lambda v:max(0,h-v)**2/(4*h)
    total=sum(p*g(v) for p,v,_ in states)
    cost=sum(p*g(v) for p,v,same in states if same)
    return base+total,cost

def joint_five(prefix,stop=False):
    """Direct integration under each state with posterior-favorite terminal action."""
    def walk(i,k,p,q):
        if i==len(prefix) or (stop and max(k,i-k)==4):
            return max(p,q)
        b=prefix[i]
        t=min(Q(1),max(Q(-1),(q-p)/(p+q)/b))
        u=(1-t)/2
        v=b*(1-t*t)/4
        left=p*(u+v)
        right=q*(u-v)
        plus=walk(i+1,k+1,left,right) if left+right else Q()
        minus=walk(i+1,k,p-left,q-right) if left+right<p+q else Q()
        return plus+minus
    return walk(0,0,Q(1,2),Q(1,2))-Q(1,2)

def verify():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(724113)
    count=0
    # The first three cases include the exact copying threshold after vote 1.
    for m in range(2,6):
        for t in range(42):
            vals=rng.sample(range(1,71),m+2)
            if t<3:
                vals[0]=32
                vals[1]=16
                vals[2]=15+t
            h=tuple(Q(k,72) for k in vals)
            base=sum(p*v/2 for p,v,_ in observe(h[:m]))
            for j in range(m+1):
                x,y=sorted(h[m:])
                short=h[:m]
                def data(z):return terms(short[:j]+(z,)+short[j:])
                b0,c0=data(x)
                b1,c1=data(y)
                assert (b1-c1-base)*x>=(b0-c0-base)*y,(m,t,j,h,'truncated')
                if j<m:
                    assert (b1-base)*x>=(b0-base)*y,(m,t,j,h,'gain')
                    assert not c0 or x==y or c1*x<c0*y,(m,t,j,h,'cost')
                if x<y and b0>base and b0-c0>=base and (j<m or b0-c0>base):
                    assert b1-c1>b0-c0,(m,t,j,h,'strictness')
                count+=1
    x,y,z,w,e=[Q(i,480) for i in (8,9,304,153,154)]
    K=lambda u,h:(u+h)/(2+u*(h-u))
    assert 0<w-K(K(-x/2,y),z)<Q(4,10**7)
    assert w-K(K(-y/2,x),z)>Q(6,10**4)
    profile=tuple(sorted([x,y,z,w,e,Q(1,10**10),Q(2,10**10)]))
    ab=abilities(profile)
    values=[]
    for name in ('2364510','3264510'):
        states=root(ab[int(name[0])])
        for i,code in enumerate(name[1:],2):
            states,g=advance(states,ab[int(code)],i)
            assert (g>0)==(i<=5),(name,i)
        v,c=terms(tuple(profile[int(j)] for j in name[:5]))
        assert c==0 and Q(1,2)+v==joint(profile,name)
        values.append(v)
    assert Q(248,10**11)<values[1]-values[0]<Q(249,10**11)
    x,y,z,w,e=Q(1,125),Q(9,1000),Q(3,4),Q(752460935507,2001764702602),Q(3,5)
    assert w==K(K(-x/2,y),z)
    values=[]
    for prefix in [(x,y,z,w,e),(y,x,z,w,e)]:
        v,c=terms(prefix)
        assert v==joint_five(prefix)
        assert v-c==joint_five(prefix,True)
        values.append((v,v-c))
    assert Q(254,10**9)<values[1][0]-values[0][0]<Q(255,10**9)
    assert values[1][1]<values[0][1]
    scans=0
    for row,d in [((1,2,3,4,5,6,7),8),((1,2,4,8,16,32,64),100),
                  ((1,2,1076,1077,1088,1120,1367),4222),
                  ((1,2,12,14,15,16,17),40),((2,3,4,12,14,15,16),62)]:
        a=tuple(Q(k,d) for k in row)
        ab=abilities(a)
        # Share the first four votes to check each of 2,520 five-position lists.
        def scan(states,names,s,prefix):
            i=len(prefix)+1
            for c in names:
                rest,g=advance(states,ab[int(c)],i,90)
                if i==5:yield (prefix+c,s+g)
                else:yield from scan(rest,names.replace(c,''),s+g,prefix+c)
        all_scores={}
        for c in '0123456':
            all_scores.update(scan(root(ab[int(c)]),'0123456'.replace(c,''),int(a[int(c)]*(1<<88)),c))
        assert len(all_scores)==2520
        top=max(all_scores.values())
        finalists=[]
        for order,lo in all_scores.items():
            if lo+15<=top:continue
            b,cost=terms(tuple(a[int(i)] for i in order))
            assert lo<=(b-cost)*(1<<90)<lo+15
            finalists.append((b-cost,order))
        best=max(v for v,o in finalists)
        assert any(v==best and set(o)==set('23456') for v,o in finalists),row
        scans+=1
    print('[PASS]',count,'exact normalized replacement tests and',scans,'full five-position scans and two exact pair counterexamples')
if __name__=='__main__':
    try:verify()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
