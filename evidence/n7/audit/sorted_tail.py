"""Independent checks for conditional monotonicity, cap and terminal tally rules."""
from fractions import Fraction as Q
from itertools import product
from sympy import symbols,cancel,diff

def require(b,msg):
    if not b:raise ValueError(str(msg))

def algebra():
    u,c,v,t,s,d,e,z=symbols('u c v t s d e z',positive=True)
    n=0
    def eq(a,b):
        nonlocal n
        n+=1
        require(cancel(a-b)==0,('identity',n))
    def D(i,v,c):return 2+i*t*v*(c-i*v)
    def K(i,v,c):return (c+i*v)/D(i,v,c)
    def P(i,v,c):return (c+i*v)*D(i,v,c)/(4*c)
    T=t*c*c
    ep,em=[K(i,v,c) for i in (1,-1)]
    pp,pm=[P(i,v,c) for i in (1,-1)]
    avg=pp*ep+pm*em
    eq(avg,(c*c+v*v)/(2*c))
    eq(pp+pm,1)
    eq(ep+em,4*c*(1-t*v*v)/(4*(1-t*v*v)-t*t*v*v*(c*c-v*v)))
    for i in (-1,1):
        p,k=P(i,v,c),K(i,v,c)
        eq(diff(p,c).subs(v,u*c),-i*u*(2-T*(1+u*u))/(4*c))
        eq(diff(k,c),2*(1-t*v*v)/D(i,v,c)**2)
        eq(p*k,(c+i*v)**2/(4*c))
        eq(diff(p,t),i*v*(c*c-v*v)/(4*c))
        eq(diff(k,t),-i*v*(c*c-v*v)/D(i,v,c)**2)
        eq(diff(k,v)*D(i,v,c)**2,i*(2-2*t*c*c+t*(c+i*v)**2))
        eq(diff(p,v),i*(2+t*(c*c-3*v*v))/(4*c))
        a=d+i*s
        den=D(i,s,d)
        cont=P(i,s,d)*(e-K(i,s,d))**2/e
        eq(cont,(e*a*den-2*a*a+a**3/(e*den))/(4*d))
        eq(diff(a*den,s,2),-6*i*t*s)
        eq(diff(cont,s).subs(s,0),i*((2+t*d*d)*e*(1-d/(2*e))**2/d
                             -(2-t*d*d)*(1-d/(2*e)))/4)
    eq((1+u)*D(-1,u*c,c)-2*(1-T*u*u),u*(2-T*(1+u*u)))
    eq((1+u)*D(1,u*c,c)-2*(1+T*u),u*(2-T*(1+u*u)))
    eq(1-ep.subs(v,c*u)/c,(1-u)*(1+T*u)/D(1,u*c,c))
    eq((1-u*u)/2-u*(1-u)**2/2-(1+u)*(1-u*u)/4,(1-u)**3/4)
    eq(1-u*u-u*(1-u)**2-(1+u)*(1-u*u)/2,(1-u)**3/2)
    eq((1-u*u)*(1-Q(35,64)),Q(29,64)*(1-u*u))
    bp=pp*diff(ep,c)
    bm=pm*diff(em,c)
    eq(bp+diff(pp,c)*(ep-em),(1-(v/c)**2)/2-bm)
    eq(Q(5,16)*((1-u*u)/2-z)-Q(3,16)*z,
       (1-u*u)/32+((1-u*u)/4-z)/2)
    eq(2*pp*ep+2*pm*em-2*v,(c-v)**2/c)
    eq(diff(pp,c,2),v*(2-t*v*v)/(2*c**3))
    eq(diff(pp*ep,c,2),v*v/(2*c**3))
    eq(diff(2*pm*em,c,2),v*v/c**3)
    eq(D(-1,u*c,c)-(2-T*(1+2*u-u*u)),T*(1-u)*(1+2*u))
    eq((2+T)/2-(2-T),3*T/2-1)
    eq((2+T)/3-(2-T),4*(T-1)/3)
    eq(diff(pp,v).subs(v,c*u), (2+T*(1-3*u*u))/(4*c))
    return n

def integrated(v,word,m,t):
    # Count votes for the original favorite. A is mass and B signed
    # state imbalance in normalized units. No posterior recursion.
    def go(i,yes,A,B):
        if yes==4 or 4+i-yes==4:
            return 2*(B if yes==4 else -B)
        h=word[i]
        cut=max(Q(-1),min(Q(1),-B/(A*h)))
        val=Q(0)
        for l,r,n in ((-1,cut,0),(cut,1,1)):
            if l==r:continue
            w=(r-l)/2
            q=h*(l+r)/2
            val+=go(i+1,yes+n,w*(A+t*q*B),w*(B+A*q))
        return val
    return go(0,2+m//2,Q(1),v)

def oriented(v,word,m,t):
    if not word:return Q(0)
    c=word[0]
    if c<=v:branches=[(1,Q(1),v)]
    else:
        branches=[]
        for i in (-1,1):
            D=2+i*t*v*(c-i*v)
            branches.append((i,(c+i*v)*D/(4*c),(c+i*v)/D))
    gain=max(Q(0),c-v)**2/c
    for i,p,k in branches:
        if 1+i*m < len(word):
            gain+=p*oriented(k,word[1:],1+i*m,t)
    return gain

def exact():
    lattice=(Q(1,6),Q(1,2),Q(5,6),Q(1))
    n=copied=active=0
    for t,v,m in product((Q(0),Q(13,21),Q(1)),(Q(0),*lattice),(-2,0,2)):
        results={}
        for w in product(lattice,repeat=3):
            score=integrated(v,w,m,t)
            require(score==2*v+oriented(v,w,m,t),('joint integral',w,v,m,t))
            results[w]=score
            n+=1
        for (c,d,e),value in results.items():
            D,E=max(d,e),min(d,e)
            cap=max(c,D),D,E
            require(results[cap]>=results[c,D,E]>=value,('cap',v,m,t,c,d,e))
            if c>=d>=e:
                for h in lattice:
                    if h>c:
                        test=results[h,d,e]-value
                        require(test>=0 and (test>0)==(h>v),('strict',v,h,m,t))
                        if h>v:active+=1
                        else:copied+=1
    print('[PASS]',n,'terminal integrals and cap tests,',active,'active raises and',copied,'copying raises')

if __name__=='__main__':
    try:
        print('[PASS]',algebra(),'exact derivative and curvature identities',flush=True)
        exact()
    except (ValueError,ArithmeticError) as exc:
        print('[FAIL]',str(exc)[:205])
        raise SystemExit(1)
