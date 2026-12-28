"""Property 1 counterexamples. Python 3 standard library, exact posterior arithmetic."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial
import sys

PROFILES = (
    (50, (1, 2, 4, 25, 28, 29, 34, 35, 37), "356784210"),
    (100000, (1247, 1456, 2931, 18031, 24592, 25414, 28417, 30341, 30886), "356784120"),
)
WIN = "356784021"
SCALE = 10**18
LIMIT = 2*comb(9, 5)

def require(ok, what):
    if not ok:
        raise ValueError(what)

def advance(states, a, b, i):
    # Before ballot i (one based), bias = n/d, joint mass = w*d/l.
    live, ticks = [], 0
    for n, d, w, l, yes in states:
        if abs(n)*b >= a*d:
            children = ((n,d,w,l,yes+int(n>0)),)
        else:
            children = []
            for e in (1,-1):
                u = a*d + e*b*n
                dd = 2*b*d*d + e*n*(a*d-e*b*n)
                children.append((e*u*d,dd,w*u,4*a*b*d*d*l,yes+int(e>0)))
        for N,D,W,L,k in children:
            if k==5 or i-k==5:
                # Only the terminal joint mass of the correct state is rounded.
                ticks += SCALE*W*(D+N if k==5 else D-N)//(2*L)
            else:
                live.append((N,D,W,L,k))
    return live,ticks

def rankings(a,b,all_words):
    def walk(states,remaining,word,total):
        i = len(word)+1
        for digit in remaining:
            if not all_words and digit=='0' and i<9:
                continue
            live,part = advance(states,a[int(digit)],b,i)
            if i==9:
                require(not live,'unstopped history')
                yield word+digit,total+part
            else:
                yield from walk(live,remaining.replace(digit,''),word+digit,total+part)
    yield from walk([(0,1,1,1,0)],'012345678','',0)

def exact_score(a,b,word):
    # Separate calculation from joint state likelihoods, including both first ballots.
    def solve(i,yes,p,q):
        if yes==5: return p
        if i-yes==5: return q
        ability=F(a[int(word[i])],b)
        cut=(q-p)/((p+q)*ability)
        if cut<=-1: return solve(i+1,yes+1,p,q)
        if cut>=1: return solve(i+1,yes,p,q)
        x=(1-cut)/2
        y=ability*(1-cut**2)/4
        A,B=p*(x+y),q*(x-y)
        return solve(i+1,yes+1,A,B)+solve(i+1,yes,p-A,q-B)
    return solve(0,0,F(1,2),F(1,2))

def verify(b,a,runner,all_words):
    require(len(a)==9 and 0<a[0] and all(x<y for x,y in zip(a,a[1:])) and a[-1]<b, 'profile')
    require(sorted(WIN)==sorted(runner)==list('012345678') and WIN[-1]!='0' and runner[-1]=='0','ranks')
    winner=exact_score(a,b,WIN)
    weak=exact_score(a,b,runner)
    excluded=0
    worst=-1
    last=0
    digits='012345678' if all_words else '12345678'
    expected=permutations(digits)
    count=0
    for word, ticks in rankings(a,b,all_words):
        target=''.join(next(expected))+('' if all_words else '0')
        require(word==target,'enumeration')
        count+=1
        last+=int(word[-1]=='0')
        if word==WIN or word==runner:
            val=winner if word==WIN else weak
            require(ticks<=SCALE*val<ticks+LIMIT,'cross-check')
            excluded+=1
        else:
            worst=max(worst,ticks+LIMIT)
    require(count==factorial(len(digits)) and next(expected,None) is None and
            last==factorial(8) and excluded==1+int(all_words),'coverage')
    require(winner>weak>F(worst,SCALE),'strict ordering')
    def floor18(x):
        return (x*SCALE).__floor__()
    print('[PASS] denominator',b,'orders',count,'weakest-last',last,'all other upper ticks',worst,flush=True)
    print('[PASS] floor at 10^18',WIN,floor18(winner),runner,floor18(weak),
          'difference',floor18(winner-weak),flush=True)

if __name__=='__main__':
    try:
        require(set(sys.argv[1:])<={'--all','--both'},'options')
        for profile in PROFILES if '--both' in sys.argv else PROFILES[:1]:
            verify(*profile,'--all' in sys.argv)
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:160])
        raise SystemExit(1)
