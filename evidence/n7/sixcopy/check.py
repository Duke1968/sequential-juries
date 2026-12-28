"""Integer signs for sorting the three initial votes when z copies on agreement."""
from sympy.polys.rings import ring
from sympy import QQ
from math import comb
import sys
R,i,j,k=ring("i,j,k",QQ)
one=R.one
t=k/4

def forms(w,x,ascending):
    def branch(a,b,c):
        # initial a,b and confirmation by c, allowing a<0 for an initial split
        v=b+a/2
        h=2+t*a/2*(b-a/2)
        n=c*h+v
        d=2*h*h+t*v*(c*h-v)
        d0=2*h*h-t*v*(c*h+v)
        confirm=v*n*n*h,v*n*d,16*b*c*h*h
        either=v*(c*c*h*h+v*v),2*v*h*h*c,8*b*c*h
        return confirm,either,(n*h,d),((c*h-v)*h,d0)
    a,b=(x,w) if ascending else (w,x)
    old=(1+x/2)**2,(1+x/2)*(2+t*x/2*(1-x/2)),4*one
    B,BE,hB,_=branch(-x,one,w)
    A,_,_,hN=branch(a,b,one)
    _,LM,hL,hM=branch(-a,b,one)
    def gap(h,*pieces):
        # Sum signed mass*(magnitude-h), clearing positive denominators.
        n,d=h
        f,g=R.zero,one
        for sign,(v,m,q) in pieces:
            f=f*q+sign*(v*d-m*n)*g
            g*=q
        return f
    def cross(u,v):return u[0]*v[1]-u[1]*v[0]
    yield 'dp',old[1]*A[2]-A[1]*old[2]
    yield 'L>B',cross(hL,hB)
    yield 'L',gap(hL,(1,A),(-1,old))
    for h,targets,name in [(hM,[None,B],'M'),(hN,[B,BE],'N')]:
        for n,target in enumerate(targets):
            base=[(1,LM)]
            if target is not None:base.append((-1,target))
            yield name+str(n)+'s',gap(h,*base)
            yield name+str(n)+'a',gap(h,*base,(1,A),(-1,old))

def coefficients(g):
    # Substitute i=I/(1+I), etc and multiply through by the common denominators.
    vals=dict(g.clear_denoms()[1])
    degrees=g.degrees()
    for h,d in enumerate(degrees):
        after={}
        for p,value in vals.items():
            for delta in range(d-p[h]+1):
                target=(*p[:h],p[h]+delta,*p[h+1:])
                after[target]=after.get(target,0)+int(value)*comb(d-p[h],delta)
        vals=after
    return len(vals)==(degrees[0]+1)*(degrees[1]+1)*(degrees[2]+1) and min(vals.values())>0,len(vals)

D=2*(1-i)/5+2*i/3
x0=D*j
def main():
    for branch,(w,x) in enumerate([((1-j)/2+D*j,x0),(D*(1-j)+(1+2*i)*j/4,D*(1-j)+j)]):
        counts=[]
        for name,g in forms(w,x,branch==0):
            ok,n=coefficients(g)
            if not ok: raise ArithmeticError(('sign',branch,name,n))
            counts.append(n)
        print('[PASS] checked coefficient counts',branch,*counts,flush=True)
if __name__=='__main__':
    try:main()
    except Exception as e:print('[FAIL]',type(e).__name__,str(e)[:180]);sys.exit(1)
