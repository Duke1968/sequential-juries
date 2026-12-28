"""Check the original affine majorizations, in parallel with opening_ratio.py."""
from ratio_bounds import D,Q,U,H,dec,positive,product,counts,test
import sympy as sy

def audit(high):
    m,T,k0,eta,z,eps,s,cap,mul = (dec('.77','.127','.8125','.97','.923','.39','.722','.36','.253') if high
                    else dec('.75','.143','.7925','.92','.90','.385','.737','.32','.255'))
    q=H-m/4
    R=(1-m/2)/(m*(2-D('.75')*T))
    phi=(1+R)*(1+T/8)/2
    test(phi<s and R<(D('.42') if high else D('.441')),'split factor')
    r=U/8+D('.75')*R/((1+R)*(2-D('.75')*T))
    test(r<(D('.25') if high else D('.26')),'relative derivative S')
    test((Q(1,4)+T/8)*s/m+q*(1/(2*m)+T/4)*mul<cap,'D0 cap')
    test((H+r<=(D('.75') if high else U)) and H<=(D('.75') if high else U),'relative derivative D0')
    test(k0*(1-k0)*(D('.66')+D('.65')*(1-k0))<(D('.12') if high else D('.14')),'scale cost')
    for case in (1,2):
        c=D('.249') if high else D('.2612' if case==1 else '.241')
        b=D('.775') if high else D('.7' if case==1 else '.6')
        a=k0 if case==1 else D('.9' if high else '.843')
        if case==1:
            f=a*(1-a)*(D('1.875')-(1+eps)*(1-a))
            slope=(1-2*a)*(D('1.875')-(1+eps)*(1-a))+(1+eps)*a*(1-a)
            test(4*(1+eps)-2*D('1.875')-6*(1+eps)*k0<0,'cubic concavity')
        else:
            h=D('.58')*a+D('.42')*z
            f=a*(1-h*h)
            slope=1-h*h-2*a*h*D('.58')
        for k in (k0,U):
            test(f+slope*(k-a)<c-b*(k-k0),'affine line')
        if high:
            test(eta*b-(D('.12') if case==1 else 0)>D('.62'),'scale slope')
        else:
            test(eta*b-(D('.14') if case==1 else 0)-D('.26')*c>(D('.43') if case==1 else D('.48')),'scale slope')
    A=(1+m/2)*(1+3*m/4)/4
    if high:
        test(A>D('.546') and q*s<D('.223'),'between weights')
        test(-A*(D('.62')-D('.25')*D('.249'))+D('.675')*q*s/4
             +D('.055')*(2-m)*cap*D('.75')<-D('.188'),'scale reduction')
        test(D('.675')*H>D('.249') and A*D('.775')/8>D('.052')
             and D('.055')*(2-m)*s/(4*m*m)<D('.021'),'middle monotonicity')
    else:
        test(D('.7')*D('.53')>Q(9,32)*D('.231'),'combined monotonicity')
        test((1+D('.26')*T)*Q(9,32)*eta+D('.26')*(D('.088')+Q(9,32)*(1+k0+Q(7,64)))<D('.44')
             and D('.668')*D('.26')<D('.18'),'tied majorant')
        test(H*D('.59')>D('.2612') and A>D('.53')
             and D('.231')*Q(9,256)+Q(7,8)*D('.1')*s/(4*m*m)<D('.037'),'middle monotonicity')
    for x in (m,U):
        if high:
            test(D('.2578')*x-D('.44')*(x-m)>D('.675')*(H-x/4)*s+D('.055')*(2-x)*cap,'no gain')
        else:
            test(x*(3-T)**2/32-D('.4')*(x-m)>D('.668')*(H-x/4)*s+Q(7,8)*(D('.145')-x/16)*cap,'no gain')
    lows=[]
    for x,d,j,r in product((m,U),(m,U),(1,) if high else (1,2),(Q(0),) if high else (Q(0),T)):
        Y=(1-d)/4+(1-x)/16
        V=(1+(1+x/2)/(2*d))/2
        S=(1+(1-x/2)/(2*d))/2
        b=H-x/4
        D0=S/4+b*mul/(2*d)
        if high:
            val=x*Q(9,32)+D('.44')*(1-x)-(1-b)*V*(D('.249')-D('.775')*Y)-D('.675')*b*S-D('.055')*(2-x)*D0
            limit=D((('.029','.028'),('.006','.001'))[x==1][d==1])
        else:
            g=D('.2612')-D('.7')*Y-D('.43')*r if j==1 else D('.241')-D('.6')*Y-D('.48')*r
            E=Q(9,32)*(1+k0+Y)+D('.088')+D('.44')*r if j==1 else D('.668')+D('.18')*r
            val=x*(Q(9,32)-Q(3,16)*r)+D('.4')*(1-x)-(1-b)*V*g-b*S*E-Q(7,8)*(D('.145')-x/16)*D0
            limit=D('.0014')
        test(val>limit,'endpoint margin')
        lows.append(val)
    print('[PASS]',len(lows),'manuscript endpoints, minimum above',min(lows)*10**9//1,'/ 10^9',flush=True)

def algebra():
    v,b,t,c,x,y,h,k,L,a=sy.symbols('v b t c x y h k L a')
    Dm=lambda v,b:2+t*v*(b-v)
    K=lambda v,b:(b+v)/Dm(v,b)
    P=lambda v,b:(b+v)*Dm(v,b)/(4*b)
    g=lambda b,v:(b-v)**2/(4*b)
    w=(c-v)*Dm(-v,c)
    z=1-k/b
    claims=[
        sy.diff(K(v,b),v)-H-(t*(3*v*v-b*b)-t*t*v*v*(b-v)**2/2)/Dm(v,b)**2,
        sy.diff(K(v,b),b)-2*(1-t*v*v)/Dm(v,b)**2,
        sy.diff(P(v,b),v)-(2+t*(b*b-3*v*v))/(4*b),
        sy.diff(P(v,b),b)+v*(2-t*(b*b+v*v))/(4*b*b),
        P(x/2,y)-P(y/2,x)-(x*x-y*y)*(8-t*(x*x+y*y))/(32*x*y),
        -sy.diff(K(-v,c),v)-(1-t*K(-v,c)*(c+2*v))/Dm(-v,c),
        w*K(-v,c)-(c-v)**2,
        sy.diff(w,v)/w+1/(c-v)+t*(c+2*v)/Dm(-v,c),
        sy.diff(g(b,v),b)-(1-v*v/b**2)/4,
        sy.diff(g(b,v),v)+(b-v)/(2*b),
        4*k*(sy.diff(g(b,k),b)+L*sy.diff(g(b,k),k)-a*g(b,k))-k*((2-2*L)*z-(1+a*b)*z**2),
        k/b*(1+k/b)*(b-k)-k*(1-(k/b)**2),
        Dm(-v,b)*sy.diff(K(-v,b),b)-1-t*v*(b-v)/Dm(-v,b)]
    for i,s in enumerate(claims):
        test(sy.cancel(s)==0,'identity '+str(i))
    print('[PASS]',len(claims),'posterior, gain and derivative identities')

if __name__=='__main__':
    try:
        algebra()
        before=len(counts)
        audit(False)
        audit(True)
        print('[PASS]',len(counts)-before,'original reductions and endpoint checks')
    except ValueError as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
