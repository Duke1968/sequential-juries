"""Outward two-state likelihood integration for witnesses near the sharp ratio."""
from fractions import Fraction as Q
from itertools import permutations
from ratio_witnesses import check
from likelihood import WITNESSES
S=1<<272

def split(row,h):
    a,b=h
    l,r,L,R,k=row
    # The cut b(q-p)/(a(p+q)) increases in q and decreases in p.
    low=max(-S,min(S,(b*(L-r)*S)//(a*(L+r)))) if L+r else -S
    high=max(-S,min(S,-((b*(l-R)*S)//(a*(l+R))))) if l+R else S
    check(low<=high,'cut order')
    # Both positive-ballot probabilities decrease with the cut on [-1,1].
    def cond(c):
        A=2*b*S*(S-c)
        B=a*(S-c)*(S+c)
        return A+B,A-B
    x,y=cond(high)
    u,v=cond(low)
    den=4*b*S*S
    check(0<=x<=u<=den and 0<=y<=v<=den,'probability')
    return ((l*x//den,-(-r*u//den),L*y//den,-(-R*v//den),k+1),
            (l*(den-u)//den,-(-r*(den-x)//den),L*(den-v)//den,-(-R*(den-y)//den),k))

def bounds(a):
    check(len(a)==7 and all(x<y for x,y in zip((0,)+a,a+(1,))),'strict domain')
    params={str(i):v.as_integer_ratio() for i,v in enumerate(a)}
    output={}
    def visit(word,left,rows,lower,upper):
        if not left:
            check(not rows and lower<=upper,'quota')
            output[word]=(lower,upper)
            return
        j=len(word)+1
        for name in left:
            ll,uu=lower,upper
            live=[]
            for row in rows:
                for p,q,r,s,k in split(row,params[name]):
                    if q==s==0:continue
                    if k==4:
                        ll+=p
                        uu+=q
                    elif j-k==4:
                        ll+=r
                        uu+=s
                    else:
                        live.append((p,q,r,s,k))
            visit(word+name,left.replace(name,''),live,ll,uu)
    for name,h in params.items():
        row,_=split((S,S,S,S,0),h)
        visit(name,'0123456'.replace(name,''),[row],0,0)
    check(output.keys()=={''.join(p) for p in permutations('0123456')},'rank set')
    return output

def strict(a,w,runner=None):
    scores=bounds(a)
    L=scores[w][0]
    U=max(pair[1] for name,pair in scores.items() if name!=w)
    check(L>U,('overlap or loss',w,a))
    if runner is not None:
        check(scores[runner][0]>max(v for name,(l,v) in scores.items() if name not in (w,runner)),
              ('runner',runner,a))
    return Q(L-U,S)

def endpoint(C):
    # Compute the output by averaging integrated likelihoods, avoiding a posterior quotient formula.
    def out(v,h):
        check(abs(v)<h,'active')
        c=-v/h
        A=(1+v)*((1-c)/2+h*(1-c*c)/4)
        B=(1-v)*((1-c)/2-h*(1-c*c)/4)
        return (A-B)/(A+B)
    n=10**24
    lo,hi=0,3*n//10
    while hi>lo+1:
        m=(lo+hi)//2
        p=Q(m,n)
        if out(-out(out(-p/2,p),p),C*p)<p:lo=m
        else:hi=m
    p=Q(lo-1,n)
    z=out(out(out(-out(out(p/2,p),p),C*p),p),p)/p
    v=Q(int(n*z),n)
    return tuple(p*x for x in (v,*(1-Q(i,10**29) for i in range(4,0,-1)),1,C))

def run_all():
    for C,w in [('2.465197359983933846','3456120'),('2.465197359983933847','3456210')]:
        strict(endpoint(Q(C)),w)
    print('[PASS] both algebraic-root bracketing profiles, 10080 two-state enclosures',flush=True)
    n=10**20
    a=tuple(Q(28706110041801080205*j,n*n) for j in
            (97351221933569179431,n-4,n-3,n-2,n-1,n,246519735998393300000))
    gap=strict(a,'3456120','3456210')
    check(gap*2**180>15824352301424642,'published margin')
    print('[PASS] sharp witness global margin and strict runner-up',flush=True)
    more=[('3456210',(1,6,7,10,11,12,13),19),('2456310',(1,2,3,4,5,6,7),13),
          ('2356410',(1,8,9,13,14,15,16),25)]
    for w,nums,d in more+[(w,*pair) for w,pair in WITNESSES.items()]:
        strict(tuple(Q(x,d) for x in nums),w)
    print('[PASS] 11 distinct witness profiles from both eight-order lists, 55440 enclosures',flush=True)
    # Compare to exact rational integration on a complete strict profile.
    from likelihood import exhaustive
    nums=(1,2,3,4,5,6,7)
    ref,seams=exhaustive(nums,10)
    values=bounds(tuple(Q(x,10) for x in nums))
    check(all(values[w][0]<=v*S<=values[w][1] for w,v in ref.items()),'exact cross-check')
    print('[PASS] all 5040 reference scores enclosed,',seams,'threshold equalities on that profile')

if __name__=='__main__':
    try:
        run_all()
    except (ValueError,ArithmeticError,KeyError,OSError) as e:
        print('[FAIL]',str(e)[:285])
        raise SystemExit(1)
