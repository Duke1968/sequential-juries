"""Exact inequalities used by the two analytic opening proofs. No floating point."""
from fractions import Fraction as Q
from itertools import product
from opening_ratio import net, x, y, d, t, ring4, require
U=Q(1)
H=U/2
def dec(*labels):
    return tuple(map(Q,labels))
def D(s):return Q(s)
def positive(a):return max(0,a)
counts=[]
def test(value,name):
    require(value,name)
    counts.append(name)

def edges(upper):
    C,T,m,k0,j0,s0=dec('2.5','.127','.77','.8125','.875','.923') if upper else dec('2.46','.143','.75','.7925','.855','.90')
    curvature,delta,moment,first,second,level=dec('.603','.34','.1289','.027','.232','.44') if upper else dec('.613','.35','.1269','.023','.235','.4')
    vp,wp,vn,wn,grow=dec('.565','.44','.506','.552','1.051') if upper else dec('.60','.42','.51','.56','1.06')
    m0,mY,mX,PX,P,p,dxA,dxB=dec('.324','.36','.165','.225','.84','.722','.83','.51') if upper else dec('.331','.38','.17','.248','.85','.737','.872','.547')
    q=H-m/4
    z=C-2
    v=Q(7,8)
    test((v-z)/(v*(C+v))<T and C*z+2*z*v>v*v,'scale cutoff')
    test((C-v)/2==k0 and (1-T)/(2+T/4)>D('.42'),'gap after confirmation')
    test(2*(17+4*T)/(4-T)**3<curvature and curvature*Q(9,16)<delta,'curvature')
    test((3-T)**2/64>moment and (3-T)*(1-T/4)/16-delta*T/8>moment,'single moment slopes')
    test(H+T/2<=vp and H+T*(3*H*H-m*m)/(2-3*T/4)**2<=vn,'posterior prior slopes')
    test(2/(2-3*T/4)**2<wn and 2*(1-T*Q(9,16))/(2+T/4)**2>wp,'opening ability slopes')
    test(2*q/(2-3*T/4)<m0 and wn/(2*m)<=mY and vn/(4*m)<=mX and
         (2+T)/(16*m*m)<=PX,'small input caps')
    gap=(1-T/4)/4-(3+T/4)/16
    test((3-T)*gap/4-delta*T*(2*q*m0*(mY+mX)+Q(9,16)*PX)>first,'first difference')
    test(Q(9,64)+Q(9,256)+delta/(8*m)<second,'second difference')
    test(1+D('.58')**2+D('.58')**4<D('1.45'),'trailer')
    test(Q(3,8)/(2-3*T/4)<D('.2') and 2/(2-3*T/4)<grow,'weak split q')
    rho=D('.508' if upper else '.51')
    test((1+T/8)/2<rho,'weak confirmation')
    test((C**2-z*z)*z/4>Q(1,20),'weak l bound')
    for ell in (Q(0),m):
        a=H-ell/4
        lo=(C-Q(3,4)-ell/8)/2
        ll=j0+ell/16
        test(lo-ell>=(1-lo)*(1-ell)/2 and ll>ell,'monotonic weak budget')
        J=D('1.45')*lo*(1-lo)**2
        V=Q(7,8)*rho*(1+grow*a)*(1-ll)
        E=Q(7,8)*positive(1-(C-H)/2)
        cap=J+a*V if upper else max(J,E,(1-a)*J+a*(E+V),(1-a)*E+a*(E+V))
        test(moment*(1-ell**2)-cap>(0 if upper else D('.0019')),'weak endpoint')
    test((1-Q(1,8))/(2-T*Q(1,8)*Q(9,8))<z,'remove dissent')
    mu,eta,theta,add=dec('.97','1.19','.70','.10') if upper else dec('.92','1.15','.63','.125')
    test(Q(3,16)/(2-3*T/4)<add,'split prior correction')
    test(m*v*(C*C-(m*v)**2)/4>mu and v*(C*C-v*v)/4>eta,'unanimous k')
    test(z*(C*C-z*z)/4-add/4>=theta and j0+m/16>s0,'split l')
    J0=D('.042' if upper else '.05')
    for a in (Q(0),T):
        k=k0+eta*a
        test(D('1.45')*k*(1-k)**2<J0*(1 if upper else 1-4*a),'unanimous payoff')
        test(dxA*J0*(1 if upper else 1-4*a)+dxB*Q(7,8)*positive(1-(j0+m/16 if not upper else s0)-theta*a)
             <2*m*(Q(1,16)-second*a),'sort y,d')
    test(wp>vp*max(H,wn) and J0/(4*m*m)<first,'sort x,y')
    test((1+H/m)*(1+T/8)/2<P and (1+m0/m)*(1+T/8)/2<p,'opening probabilities')
    test(P*(Q(3,4)/(2*m*m)+(2+T)/(8*m))<dxA,'unanimous derivative')
    test(q*(m0/(2*m*m)+(2+T)*wn/(4*m))+p/(4*m*m)<dxB,'split derivative')

    lam,cp,cw,g0,rSlope,Dmax,Imax,eps=dec('2.19','.616','2.70','1.08','.565','.175','.56','.39') if upper else dec('2.125','.632','2.69','1.02','.60','.189','.61','.385')
    # For every C>=C_min, k<1 implies D(-u,C)>C-u. Correction to .5 in K_v
    # is at most t*[C+(2-C/2)u]/(C-u), decreasing in C and increasing in u.
    test((C+(2-C/2)*v)/(C-v)<lam and 1/(C-v)<cp and (C+2*v)/(C-v)<cw,'active C derivatives')
    test((1+vp)/(2*k0)<g0 and 3*k0*k0-1>T/2,'log factors')
    gap0=1-k0-eta*t
    pol=(H-lam*t)*(H-g0*gap0)-(cp+cw*t)*gap0
    net(pol,ring4.one,((0,1),)*3+((Q(0),T),),'J monotone')
    test(H+2*T/(2-2*T)**2<D('.60') and H+(2+T)/(16*m)<D('.68'),'H both slopes')
    test((1-s0)/2+1/(8*s0)<Dmax and 10*(1-s0)<=1,'H high')
    test(1/(2*s0)-10*H<-4 and 1-D('.68')*D('.60')>2*(1-s0),'N')
    s=D('.666')
    test((1+m0)/2<=s and (C+(2-C/2)*s)/(C-s)<D('1.92')
         and 1/(C-s)<D('.558') and (C+2*s)/(C-s)<D('2.14'),'tied weight')
    test(4*(H-D('1.92')*T)>D('.558')+D('2.14')*T
         and (1-s0)+2*rSlope*Dmax+Q(9,32)<Imax,'tied gain')
    floorU=3*m/(4*(1+T/8))
    floorA=(1+m/2)*(1+floorU)/4
    test(floorU>D('.552') and floorA>(D('.542') if upper else D('.53')) and
         q*p<(D('.223') if upper else D('.231')),'A,B')
    c1=(1-3*(m/2)**2+T/2*(H*H))/8
    c2=(1-3*floorU**2+T/2)/4
    test(c1<D('.08') and c2<D('.13'),'U_x and K_v')
    a=(Q(3,4)-m*m)/4
    b=(3*Q(9,16)-m*m)/4
    test((a+b)/4+a*b*T/2<D('.11'),'u_x')
    test(lam/8+(D('.08')*H+D('.13')/4)/2<D('.33'),'k_x')
    ca,cb=dec('.058','.365') if upper else dec('.0625','.375')
    test((1-m)/4<=ca and (Q(3,2)-m)/2<=cb,'log P')
    for r in (Q(0),T):
        derivative=Q(1,3)-ca*r+(Q(1,4)-D('.08')*r)*(Q(4,7)-cb*r)-(U/8+D('.11')*r)*(cp+cw*r)
        test(derivative>eps-D('.65')*r,'log AW')
    test(k0*(2-2*T)/4>D('.69')*D('.08') and (U/8+D('.11')*T)/2<D('.08'),'p increases')
    test(floorA*k0*((D('1.875')-2*(1+eps)*(1-k0))*k0-eps*(1-k0)**2)>level
         and 2*floorA*k0**3>level,'b slope')
    test(Imax*vn/4<(D('.075') if upper else D('.078')),'opening tie')
    zmax=(1-s0)/(2-2*T)
    if upper:
        test(s0*(1-s0*s0)+D('.535')*s0*s0<D('.6') and 9*D('.95')/16<D('.535'),'first small')
        test(zmax<D('.045') and (1-zmax/D('.95'))/2-Q(1,4)*H>D('.3'),'first large H')
        test(2*(1-T)/4>D('.43') and 2-2*T>D('1.74'),'first scale')
        test(D('.3')*(s0**2+s0*D('1.74')*D('.43'))>D('.46')
             and Q(9,16)+(D('.875')-D('.46'))*(1-s0)<D('.6'),'first large')
        test(1+zmax/(2*m*m)<D('1.04') and D('.577')+(1-s0)*(D('1.04')-D('.577'))/2<D('.6'),'second')
    else:
        test(zmax<D('.059') and (1-zmax/m)/2-D('.27')/4>D('.39') and
             (1+zmax/m)/4<D('.27'),'h slope')
        test(s0*(1-s0*s0)+Q(27,64)*s0**2<D('.513') and 9*(1+k0)/32>D('.504'),'first small')
        test((D('.61')-D('.504'))**2/(2*D('.61'))<D('.01'),'tie cost')
        test(floorA*(C-v)**2*(1+k0)*D('.42')/4>q*p*Q(9,16),'cross-history saving')
        test(H-zmax>D('.44') and 1+zmax/(2*m*m)<D('1.053')
             and D('.556')+(D('1.053')-D('.556'))*(1-s0)/2<D('.59'),'second')

def main():
    for high in (False,True):
        start=len(counts)
        edges(high)
        print('[PASS]',len(counts)-start,'rational checks plus J controls for',('between' if high else 'lower_open'),flush=True)

if __name__=='__main__':
    try:
        main()
    except ValueError as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
