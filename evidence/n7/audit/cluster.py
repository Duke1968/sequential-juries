"""Independent integer interval certificate for the equal-ability neighborhood."""
from fractions import Fraction as Q
from itertools import permutations
S=1<<80

def check(b,msg):
    if not b:
        raise ValueError(msg)

class Box:
    __slots__=('l','h')
    def __init__(self,l,h):
        if l>h:raise ValueError('empty interval')
        self.l,self.h=l,h
    @staticmethod
    def exact(a,b=None):
        return Box(int((a*S)//1),int(-(-(a if b is None else b)*S//1)))
    def __neg__(x):return Box(-x.h,-x.l)
    def __add__(x,y):
        if isinstance(y,int):return Box(x.l+y*S,x.h+y*S)
        return Box(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if isinstance(y,int):
            return Box(x.l*y,x.h*y) if y>=0 else Box(x.h*y,x.l*y)
        a=(x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h)
        return Box(min(a)//S,-(-max(a)//S))
    __rmul__=__mul__
    def __truediv__(x,y):
        if isinstance(y,int):
            check(y>0,'nonpositive integer')
            return Box(x.l//y,-(-x.h//y))
        check(y.l>0,'division across zero')
        return Box(min(x.l*S//y.l,x.l*S//y.h),-min(-x.h*S//y.l,-x.h*S//y.h))

Z=Box(0,0)
class Scale:
    __slots__=('v','s')
    def __init__(self,v,s=Z):
        self.v,self.s=v,s
    def __neg__(x):return Scale(-x.v,-x.s)
    def __add__(x,y):
        if isinstance(y,int):return Scale(x.v+y,x.s)
        return Scale(x.v+y.v,x.s+y.s)
    __radd__=__add__
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if isinstance(y,int):return Scale(x.v*y,x.s*y)
        return Scale(x.v*y.v,x.v*y.s+x.s*y.v)
    __rmul__=__mul__
    def __truediv__(x,y):
        if isinstance(y,int):return Scale(x.v/y,x.s/y)
        q=x.v/y.v
        return Scale(q,(x.s-y.s*q)/y.v)

def transition(v,b,t,sign):
    # Tight corner values by monotonicity, differentiated from the defining equation.
    y=sign*v
    lo,hi=Q(y.v.l,S),Q(y.v.h,S)
    l,u=Q(b.v.l,S),Q(b.v.h,S)
    t0,t1=Q(t.v.l,S),Q(t.v.h,S)
    a,c=(t0,t1) if sign==1 else (t1,t0)
    den=lambda x,h,r: 2+r*x*(h-x)
    k=lambda x,h,r:(h+x)/den(x,h,r)
    p=lambda x,h,r:(h+x)*den(x,h,r)/(4*h)
    K=Box.exact(k(lo,l,c),k(hi,u,a))
    P=Box.exact(p(lo,u if sign==1 else l,a),p(hi,l if sign==1 else u,c))
    d=2+t.v*y.v*(b.v-y.v)
    ks=((1-t.v*K*(b.v-2*y.v))*y.s-y.v*(b.v-y.v)*K)/d
    ps=((2+t.v*(b.v*b.v-3*y.v*y.v))*y.s+y.v*(b.v*b.v-y.v*y.v))/(4*b.v)
    return Scale(K,ks),Scale(P,ps)

def enclose(b,t):
    half=Scale(Box.exact(Q(1,2)))
    zero=Scale(Z)
    def visit(k,margin,v):
        if k+abs(margin)==8:
            check(margin>0,'wrong deciding sign')
            return v/2,half,[zero]*(7-k)
        check(0<=v.v.l<=v.v.h<b.v.l,'copy possible')
        ratio=v/b
        if k==6:
            check(margin==0,'quota')
            return (b+ratio*v)/4,ratio/2,[(1-ratio*ratio)/4]
        nodes=[]
        for i in (1,-1):
            z,p=transition(v,b,t,i)
            value,slope,g=visit(k+1,1+i*margin,z)
            nodes.append((z,p,value,slope,g))
        (x,p,F,f,A),(y,q,G,g,B)=nodes
        # Combine the two sign derivatives before taking interval endpoints.
        dv=(F-G)*(2+t*(b*b-3*v*v))/(4*b)
        db=(G-F)*ratio*(2-t*(b*b+v*v))/(4*b)
        for i,z,slope in ((1,x,f),(-1,y,g)):
            dv+=i*(1+i*ratio)*(1-t*z*(b-2*i*v))*slope/4
        db+=(1-t*v*v)*(x*f+y*g)/(2*b)
        return p*F+q*G,dv,[db]+[p*h+q*k0 for h,k0 in zip(A,B)]
    _,marg,grad=visit(1,1,b/2)
    return [marg/2]+grad

def proof():
    # Strictly ordered blocks, in descending slot importance.
    blocks=((3,),(2,),(1,),(4,0),(5,),(6,))
    links=[(a,b) for l,r in zip(blocks,blocks[1:]) for a in l for b in r]
    left={''.join(o) for o in permutations('0123456') if all(o[a]>o[b] for a,b in links)}
    check(left=={'3456210','2456310'},'linear extensions')
    for cut,start,mult in ((Q(249,250),0,1250),(Q(99,100),64,5000)):
        low=S
        for i in range(start,256):
            t=Scale(Box.exact(Q(i,256),Q(i+1,256)),Box.exact(1))
            g=enclose(Scale(Box.exact(cut,1)),t)
            least=min(g[x].v.l-g[y].v.h for x,y in links)
            low=min(low,least)
            check(mult*least>S,('ranking',i,mult,least))
            delta=g[0]-g[4]
            if not start:
                check(250*delta.s.l>S,('slope',i,delta.s.l))
                if i<=85:check(delta.v.h<0,('lower end',i))
                if i>=192:check(delta.v.l>0,('upper end',i))
            elif i>=240:
                check(delta.v.l>0,('broad end',i))
        print(f'[PASS] {256-start} scale slices, lower ratio {cut}, '
              f'least derivative difference >= {10**9*low//S}/10^9',flush=True)

if __name__=='__main__':
    try:
        proof()
    except Exception as e:
        print('[FAIL]',type(e).__name__,str(e)[:160])
        raise SystemExit(1)
