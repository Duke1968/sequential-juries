// Convexity in v after averaging over both signs at H.
bool convex(Box b){
 R v=b[0],t=b[1],C=b[2],H=1,c=b[3],lower=0;
 for(int j:{1,-1}){
    const int n=1;
    R x=signedval(v,j),uu=bias(v,H,t,j),u=signedval(uu,n);
    R k=bias(uu,C,t,-n);
    if(k.l>=c.h)continue;
    bool may=k.h>=c.l;
    k.h=min(k.h,c.h);R w=c;w.l=max(w.l,k.l);
    R a=kv(x,H,t,1),pp=0-3*t*x/(2*H),p=P(x,H,t);
    R E=plus(2*w-C+u-w*t*u*(C+u)),Ep=1-w*t*(C+2*u);
    R kp=0-cut(kv(u,C,t,-1),0,2*S);
    R J=k*sq(E)/(4*w),J1=kp*sq(E)/(4*w)+k*E*Ep/(2*w);
    R kpp=2*t*(k+(C+2*u)*kp)/D(0-u,C,t);
    R J2=k*sq(Ep)/(2*w)+kp*E*Ep/w-t*k*E+kpp*sq(E)/(4*w);
    R cur=pp*J+signedval(1/(2*H)-pp*uu,n)*J1+p*sq(a)*J2;
    lower=lower+(may?cap(cur,0):cur);
 }
 return (lower+allow(c)).l>=0;
}

