namespace trial {
// Midfour slots x,y,w,b,c,e,t. Here a denotes b.
using namespace midfour;
using uw::Engine;
R dI(R x,R t){
 R V=t*x,k=lo(1,t*(1-x)/(1-V)),D=4-k*V;
 R dk=0-t*(1-t)/((1-V)*(1-V));
 return (1-2*x)*(1-t*(1-x)/D)+t*x*(1-x)*(1-(1-x)*(dk*V+t*k)/D)/D;
}
R I1(R x,R t){
 R V=t*x,k=lo(1,t*(1-x)/(1-V));
 return x*(1-x)*(1-t*(1-x)/(4-k*V));
}
R rate2(R q,R w,R y,R t){
 R X=q*q,V=t*X;
 R y1=lo(1,t*(y*y-X)/(1-V)),w1=lo(1,t*(w*w-X)/(1-V));
 R L=4*(1-V)/((4-y1*V)*(4-w1*V));
 R H=X+(y*y-X)*(1-V)/(4-y1*V);
 R p=prob(q,y,t);
 R m=0,n=0;
 for(int i:{1,-1}){
    R v=i>0?plusK(q,y,t):km(q,y,t),X1=v*v;
    R u=i>0?plusK(q,w,t):km(q,w,t),X0=u*u;
    R dp=i*q*(t*(X+y*w)-2)/(4*y*w);
    R dv=2*(1-V)/(den(i*q,y,t)*den(i*q,w,t));
    R J=I1(X0,t),K=I1(X1,t);
    R pi=i>0?p:1-p;
    m=m+pi*K;
    n=n+dp*J+pi*(v+u)*dv*dI(hull(X0,X1),t);
 }
 R A=(1+3*H-t*m)/4;
 return 1-A/(w*y)-(3*(y+w)*L-t*n)/(4*y);
}
R dtail(R q,R h,R w,R a,R c,R e,R t){
 R ans=0;
 for(int i:{1,-1}){
   R v=i>0?plusK(q,h,t):km(q,h,t),p=i>0?prob(q,h,t):1-prob(q,h,t);
   R D=den(i*q,h,t);
   R dv=(0-2*(1-t*q*q))/(D*D);
   R dp=i*q*(2-t*(q*q+h*h))/(4*h*h);
   for(int j:{1,-1}){
     R u=j>0?plusK(v,1,t):km(v,1,t);
     if(u.l>=w.h)continue;
     R z=j>0?prob(v,1,t):1-prob(v,1,t);
     R dz=j*dv*(2+t*(1-3*v*v))/4;
     R du=j*dv*(1-u*t*(1-2*j*v))/den(j*v,1,t);
     R hw=w,hu=u;hu.h=min(u.h,w.h);hw.l=max(u.l,w.l);
     auto o=Engine{{0,0,1,hw,a,c},t,e}.get(hu,3,1+j*(1+i));
     R term=(dp*z+p*dz)*o.g+p*z*(o.v*du+o.d[3]);
     ans=ans+(u.h>=w.l?hull(0,term):term);
   }
 }
 return ans;
}
bool switch24(B b){
 auto [x,y,w,a,c,e,t]=b;
 R q=half(x),L=rate2(q,w,y,t);
 if(L.h<=0)return false;
 R h=hull(w,y);
 if((L+dtail(q,h,h,a,c,e,t)).l>0)return true;
 return false;
}

// Alternative lower bound using the constant term at t=0.
// Both expressions are valid through-four lower bounds for w>=27/32.
R sharp(R q,R w,R y,R t){
 R X=q*q,V=t*X;
 R y1=lo(1,t*(y*y-X)/(1-V)),w1=lo(1,t*(w*w-X)/(1-V));
 R L=4*(1-V)/((4-y1*V)*(4-w1*V));
 R H=X+(y*y-X)*(1-V)/(4-y1*V);
 R p=prob(q,y,t);
 R m=0,n=0;
 for(int i:{1,-1}){
    R v=i>0?plusK(q,y,t):km(q,y,t),X1=v*v;
    R u=i>0?plusK(q,w,t):km(q,w,t),X0=u*u;
    R dp=i*q*(t*(X+y*w)-2)/(4*y*w);
    R dv=2*(1-V)/(den(i*q,y,t)*den(i*q,w,t));
    R J=I1(X0,t),K=I1(X1,t);
    R pi=i>0?p:1-p;
    m=m+pi*K;
    n=n+dp*J+pi*(v+u)*dv*dI(hull(X0,X1),t);
 }
 R A=(1+3*H-t*m)/4;
 R W=pt(w.l),Y=pt(y.l);
 R base=1-(4+9*pt(X.h)+3*(W*W+W*Y+Y*Y))/(16*W*Y);
 R Dy=4-y1*V,Dw=4-w1*V;
 R Iy=X*(y*y-X)*(1-t*(y*y-X)/Dy);
 R inc=X*(1-t*(y*y-X)/Dy-4*t*(w*w-X)/(Dy*Dw));
 R improved=base+t*((3*Iy+4*m)/(16*w*y)+(3*(y+w)*inc+4*n)/(16*y));
 return hi(improved,1-A/(w*y)-(3*(y+w)*L-t*n)/(4*y));
}

}
