namespace tight {
R diff(R z,R c,R a,R b,R da){
 R k=pt(S+da.h),L=hull(frac(c,a),frac(z,b));
 R r=hi(pt(L.l),lo(pt(L.h),k));
 return r*(r-2*k);
}

R bound(R e,R f,R a,R b,R da){
 R A=frac(f,a),B=frac(e,b);
 R u=(A+B)*lo(0,-1-da)+A*B;
 if(f.l>e.h)u=hi(u,(gain(e,b)-gain(f,a))/(f-e));
 return hi(u,diff(e,f,a,b,da));
}
struct T{R a,b,s;};
T operator+(T x,T y){return {x.a+y.a,x.b+y.b,x.s+y.s};}
R meet(R x,R y){return {max(x.l,y.l),min(x.h,y.h)};}
T prod(T x,T y){
 return {x.a*y.a,x.b*y.b,meet(x.s*y.a+x.b*y.s,x.s*y.b+x.a*y.s)};
}

R rel; // e/d, common to both orders
R terminal(R v,R d,R t,int i){
 R j=gain(d,v);
 if(v.l>=d.h)return j;
 R v0=lo(v,d),k=i>0?plusK(v0,d,t):km(v0,d,t),q=prob(v0,d,t);
 j=j+(i>0?q:1-q)*gain(d*rel,k);
 return j;
}
T last(T v,R d,R t,int m){
 if(min(v.a.l,v.b.l)>=d.h)return {0,0,0};
 int i=-m;
 R a=terminal(v.a,d,t,i),b=terminal(v.b,d,t,i);
 R h=hull(v.a,v.b),u=1-frac(d,h),L=t*d*d;
 R k=i>0?plusK(u,1,L):km(u,1,L);
 R w=frac(rel,k);
 R A=(2+L*(1-3*u*u))/4,B=(1+i*u)*(1-k*L*(1-2*i*u))/2;
 R term=w*(pos(rel-k)*A-B);
 if(rel.l==0&&rel.h==S){
  R q=pt(B.h),a=pt((A*k).l);
  if(q.h>0)term.l=max(term.l,(0-q*q/(q+4*a+2*lo(a,q/3))).l);
  term.h=min(term.h,pos((1-k)*((1-k)*A-B)).h);
 }
 R der=0-2*(1-u)+i*term;
 if(h.h>=d.l)der=hull(0,der);
 return {a,b,der*v.s};
}
T fifth(T x,R z,R d,R c,R t,int m){
 auto [v,w,r]=x;
 if(v.l>=d.h&&w.l>=z.h)return {0,0,0};
 T value={gain(d,v),gain(z,w),bound(z,d,v,w,r)};
 // bound is one-sided, so retain the full upper secant for subsequent products.
 R range=hull(frac(d,v),frac(z,w));
 R raw=range*(range-2*(1+r));
 value.s={max(value.s.l,raw.l),raw.h};

 R V=lo(v,d),W=lo(w,z);
 R D=v.h<=d.l&&w.h<=z.l?r:hull(r,-1);
 R q=prob(V,d,t),p=prob(W,z,t);
 if(d.l>z.h)D=meet(D,(W-V)/(d-z));
 for(int i:{1,-1}){
   if(m==2*i)continue;
   R dp=i*(V*(2-t*(V*V+z*d))/(z*d)+D*(2+t*(z*z-V*V-V*W-W*W))/z)/4;
   if(d.l>z.h)dp=meet(dp,i*(p-q)/(d-z));
   T mass=i>0?T{q,p,dp}:T{1-q,1-p,dp};
   R K=i>0?plusK(V,d,t):km(V,d,t),J=i>0?plusK(W,z,t):km(W,z,t);
   if(c.h<=min(K.l,J.l))continue;
   R avg=mean(K,J);
   R der=(i*t*avg*mean(V,W)-1+i*D*(1-t*avg*(mean(z,d)-i*(V+W))))/mean(den(i*V,d,t),den(i*W,z,t));
   if(d.l>z.h)der=meet(der,(J-K)/(d-z));
   value=value+prod(mass,last({K,J,der},c,t,1+i*m));
 }
 return value;
}
I conditional(A a,int k){
 auto [u,z,d,c,e,t]=a;bool agree=k;
 R l=1-t*u*u,D=4*l-t*t*u*u*(d*d-u*u),F=4*l-t*t*u*u*(z*z-u*u);
 R ans=hi(4*l*l*l*(d+z)/(D*F),l*(d+z)/4);
 for(int i:{1,-1}){
    R v=i*u,r=i>0?plusK(u,z,t):km(u,z,t),rp=i>0?plusK(u,d,t):km(u,d,t);
    R A=i>0?prob(u,z,t):1-prob(u,z,t),Ap=i>0?prob(u,d,t):1-prob(u,d,t);
    R dA=(0-v)*(2-t*(v*v+z*d))/(4*z*d);
    R dr=2*l/(den(v,z,t)*den(v,d,t));
    for(int j:{1,-1}){
      int m=1+j*(1+(agree?2*i:0));
      if(m==4)continue;
      R h=j>0?plusK(r,1,t):km(r,1,t),hp=j>0?plusK(rp,1,t):km(rp,1,t);
      
      R b=j>0?prob(r,1,t):1-prob(r,1,t),bp=j>0?prob(rp,1,t):1-prob(rp,1,t);
      R V=j*r,U=j*rp;
      R db=(2+t*(1-V*V-V*U-U*U))*j*dr/4;
      R dh=(1-h*t*(1-V-U))*j*dr/den(U,1,t);
      T path=prod(prod({A,Ap,dA},{b,bp,db}),fifth({h,hp,dh},z,d,c,t,m));
      if(d.l>z.h)path.s=meet(path.s,(path.b-path.a)/(d-z));
      ans=ans+path.s;
    }
 }
 return ans.l;
}

bool test(A o){
 auto [x,y,z,c,d,t]=o;
 R q=half(x),p=prob(q,y,t);
 I f=conditional({plusK(q,y,t),z,c,d,0,t},1);
 I g=conditional({km(q,y,t),z,c,d,0,t},0);
 I r=f>g?p.l:p.h;
 return r*f+(S-r)*g>0;
}
bool passes(A o,int n){
 for(int k=0;k<n;k++){
    rel=R(k*S/n,(k+1)*S/n);
    if(!test(o))return false;
 }
 return true;
}
}
