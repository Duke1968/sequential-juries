"""Direct stopping-rule test of seven-voter agreement curvature."""
import numpy as np

def value(v,t,z,C,c,d,e):
    def visit(u,seq,red,blue):
        if not seq or max(red,blue)>=4:
            return 0
        b=seq[0]
        out=np.maximum(b-np.abs(u),0)**2/(4*b)
        for sign in (1,-1):
            x=sign*u
            D=2+t*x*(b-x)
            P=np.where(x>=b,1,np.where(x<=-b,0,(x+b)*D/(4*b)))
            k=np.where(np.abs(x)>=b,u,sign*(x+b)/D)
            out+=P*visit(k,seq[1:],red+(sign==1),blue+(sign==-1))
        return out
    return 4*C*(v/2+visit(v,[z,C,c,d,e],2,0)-C/4)

def hunt(n=20000,reps=15):
    rng=np.random.default_rng(67389)
    failures=0
    crossings=0
    for i in range(reps):
        rows=rng.random((7,n))
        v,t,z,C,c,d,e=rows
        v[:]=.0003+.7494*v
        C[:]=2+(.88*rng.random(n)**3 if i%3 else 0)
        t[:]=t/C**2
        if i%2:c[:]=.55+.45*c
        d[:]=.55+.45*d
        e[:]=d*e
        if i%5==0:v[:]=np.clip(z+.0003*(2*rng.random(n)-1),.0003,.7497)
        if i%5==1:
            r=(v+z)/(2+t*v*(z-v))
            r=np.where(v<z,r,v)
            k=(C-r)/(2-t*r*(C+r))
            c[:]=np.clip(k+.0001*(2*rng.random(n)-1),.01,1)
        step=.0002
        f=value(v,t,z,C,c,d,e)
        diff=(value(v-step,t,z,C,c,d,e)+value(v+step,t,z,C,c,d,e)-2*f)/step**2
        def k(x):
            r=np.where(x>=z,x,(x+z)/(2+t*x*(z-x)))
            return (C-r)/(2-t*r*(C+r))
        cross=(k(v-step)>c)&(k(v+step)<c)&(c<d)
        if np.any((diff<11/16-1e-5)&~cross):
            idx=np.flatnonzero((diff<11/16-1e-5)&~cross)[0]
            print('[FAIL] curvature away from threshold',diff[idx],*rows[:,idx])
            raise SystemExit(1)
        crossings+=int(np.sum(cross))
        failures+=int(np.sum(diff<0))
    print('[PASS]',n*reps,'curvature probes,',crossings,
          'threshold crossings, all',failures,'negative differences crossed the predicted threshold')

if __name__=='__main__':
    hunt()
