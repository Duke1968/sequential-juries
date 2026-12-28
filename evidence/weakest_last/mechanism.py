"""Exact comparisons of all six tails after 356784 at the /50 witness."""
from fractions import Fraction as F
from itertools import product,permutations
a=[F(x,50) for x in (1,2,4,25,28,29,34,35,37)]
def succ(p,q,x,sg):
    t=max(-1,min(1,(q-p)/(a[x]*(p+q))))
    m=(1-sg*F(t))/2
    d=sg*a[x]*(1-t*t)/4
    return p*(m+d),q*(m-d)
def value(p,q,y,z,word):
    if y==5:return p
    if z==5:return q
    v=F(0)
    for e in (-1,1):
        P,Q=succ(p,q,int(word[0]),e)
        if P+Q:v+=value(P,Q,y+(e>0),z+(e<0),word[1:])
    return v
def relevant():
    for line in product((1,-1),repeat=5):
        sig=(1,)+line
        y=sig.count(1)
        if not 2<=y<=4:continue
        p=q=F(1,2)
        for h,e in zip('356784',sig):
            p,q=succ(p,q,int(h),e)
            if not p+q:break
        if p+q and abs(p-q)<a[2]*(p+q):
            vals={s:2*value(p,q,y,6-y,s) for s in tails}
            name=''.join('+' if i==1 else '-' for i in sig)
            yield name,y,(p-q)/(p+q),2*(p+q),{s:vals['021']-x for s,x in vals.items()}

tails=[''.join(w) for w in permutations('012')]
def check(ok,msg):
    if not ok:raise ValueError(msg)
def run():
    from verify import exact_score,PROFILES
    d,A,_=PROFILES[0]
    check([F(x,d) for x in A]==a,'profile')
    ref=exact_score(A,d,'356784021')
    rows=list(relevant())
    expected={'++-++-':(0,0),'++---+':(-55641267,8624223),
              '+-+--+':(52150591,-1134368),'+--++-':(14999581,-12474)}
    check(len(rows)==4 and {r[0] for r in rows}==set(expected),'support')
    for line,y,x,mass,gap in rows:
        u,v=gap['120'],gap['210']
        check((u*10**14//1,v*10**14//1)==expected[line],line)
        if y!=3:check(not u and not v,'untied')
        elif line=='++---+':check(abs(x)<a[0],'first active')
        else:check(a[1]<abs(x)<a[2],'second active')
    for tail in tails:
        gap=sum(r[-1][tail] for r in rows)
        check(gap==ref-exact_score(A,d,'356784'+tail),'joint score '+tail)
        check(tail=='021' or gap>0,'suffix '+tail)
    print('[PASS] 4 relevant sign pairs, 3 tied contrasts, all 6 suffix differences exact')
if __name__=='__main__':
    try:run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:110])
        raise SystemExit(1)
