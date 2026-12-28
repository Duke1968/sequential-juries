"""Independent sharp-criterion check from unrounded posterior gains."""
from math import prod
from sympy.polys.rings import ring
from sympy import ZZ
from suffix_all import difference,substitute,bernstein,require

def verify():
    full=substitute(difference('full'),'full',(40,5,36,18))
    require(len(full)==41*6*37*19,'full tensor extent')
    data=[]
    _,a,q,Y=ring('a,q,Y',ZZ)
    w=2*q-1
    sign=a**3*(5*Y-1)+a**2*(11+4*a+(6*a-5)*Y)*w+a*(1-a)*(3+4*a+a*Y)*w**2+(1-a)**2*w**3
    for i in range(41):
        for j in range(6):
            for k in range(37):
                offset=((6*i+j)*37+k)*19
                row=full[offset:offset+19]
                if k%2:
                    require(not any(row),'odd posterior exponent')
                    continue
                require(row[0]==2**18*sign.get((i,j,k//2),0),'zero scale coefficients')
                data.extend(row)
    print('[PASS] exact zero-scale equality, parity and degree',flush=True)
    shape=(40,5,18,18)
    stride=prod(n+1 for n in shape[1:])
    require(len(data)==41*stride,'compressed shape')
    for higher,qr,yr in [(True,(1,2,2),(1,5,5)),(False,(15,16,30),(0,1,5))]:
        out=data.copy()
        if not higher:
            # Subtract in the power basis before any domain transform.
            for start in range(0,len(out),19):
                c=out[start]
                out[start]=0
                out[start+1]+=2*c
                out[start+2]-=c
        box=[(0,1,1),qr,yr,(0,1,1)]
        for j in (3,2,0,1):
            bernstein(out,shape,j,*box[j])
        require(min(out)>=0 and max(out[1::stride])>0,'strict Bernstein support')
        print('[PASS]',('high' if higher else 'low'),len(out),'controls,',
              sum(z>0 for z in out),'positive',flush=True)
    # Check algebra used for the active tail bound and the opening screen.
    _,a,b,t=ring('a,b,t',ZZ)
    d2=1-a
    # 4d(b+d)=(2d)(2b+2d) at d=(1-a)/2 and b=a+1/2.
    require(8*a-a*d2*(1+2*a+d2)-2*(2*a+1)+2*d2==a**2*(1+a),'last vote activity')
    # v=a, opening dissent denominator D, m=(1-v)/D.
    D=2-t*a*(1+a)
    require(D-(1-a)*(2+a)==(1-t)*a*(1+a),'first split')
    require(3-a-2*a*(2+a)==(1-2*a)*(3+a),'second split')
    print('[PASS] last vote activity and opening screen factorization')
if __name__=='__main__':
    verify()
