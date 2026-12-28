"""Global Bernstein coefficient checks for the middle exchange."""
from collections import defaultdict
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'topfive'))
import coefficients as cf


def certify(p,den):
    x={idx:int(val) for idx,val in p.terms()}
    n=1
    # t=64Z/(169(1+Z)); all transformed coefficients are checked.
    assert den == 169
    for i,(degree,a,d,f) in enumerate(zip(p.degree_list(),(0,1,0),(2,2,den),(1,2,64))):
        n*=degree+1
        out=defaultdict(int)
        for idx,w in x.items():
            k=idx[i]
            for l in range(degree+1):
                h=d**(degree-k)*sum(comb(k,j)*comb(degree-k,l-j)*a**(k-j)*f**j for j in range(max(0,l+k-degree),min(k,l)+1))
                out[idx[:i]+(l,)+idx[i+1:]]+=w*h
        x=out
    assert len(x)==n and min(x.values())>=0
    return n


def proof():
    v,z,t,Y=cf.v,cf.z,cf.t,cf.one
    first,second=list(cf.margins())[:2]
    gains=[cf.combine(cf.moment(z,Y,u),cf.moment(Y,z,u),-1) for u in (v,-v)]
    n,d=cf.combine(*gains,1)
    third=(320*n-(1-z*z)*(20-23*t)*d).exquo(1-z)
    counts=[]
    for p in (first,second,third):
        counts.append(certify(p,169))
    print('[PASS] probability and moment coefficients',counts)


if __name__=='__main__':
    try:
        if not __debug__:raise ArithmeticError('enable assertions')
        proof()
    except Exception as error:
        print('[FAIL]',type(error).__name__)
        sys.exit(1)
