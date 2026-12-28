namespace vs{
R inv(R v,R h,R t){return 2*(1-t*v*v)/(den(v,h,t)*den(v,1,t));}
R sec(R v,R k,R h,R t){return (2-t*(h*h-h*(v+k)-v*k))/(den(v,h,t)*den(k,h,t));}
R corr(R w,R b,R k,R t,R p){
 if(k.h<=b.l)return 0;
 R r=pos(k-b);
 R f=(1-t*w*w)/den(w,1,t);
 if(b.h<S)f=lo(f,r/(1-b));
 return p*r*f/b;
}
// Signed 3-1 comparison. Above b a leader-favored input can still
// gain from sorting. This lower bound increases with b.
R leader(R w,R b,R t){
 R P=1-prob(w,1,t),k=km(w,1,t);
 return pt((P*(4*k+gain(b,k))/(1-pt(b.l))).l);
}
R F(R w,R b,R t,int i){
 if(i>0&&w.l>=b.h)return 0;
 if(i<0&&w.l>=b.h)return leader(w,b,t);
 R clip;
 bool overlap=w.h>b.l;
 if(overlap){
   if(i<0)clip=leader(R(max(w.l,b.l),w.h),b,t);
   w.h=min(b.h,w.h);b.l=max(b.l,w.l);
 }
 R r=i*w,k=i>0?plusK(w,1,t):km(w,1,t);
 R p=i>0?prob(w,1,t):1-prob(w,1,t);
 R Z=t*w*w;
 R V=(1+b*b)*(2-Z)+2*b*(1-Z)-(1+b)*r*(2-Z-t*b)-2*w*w;
 R J=(1-Z)*(1-Z)*V/(4*b*den(r,1,t)*den(r,b,t))-corr(r,b,k,t,p);
 if(k.l<b.h){
   R v=i>0?plusK(w,b,t):km(w,b,t),K=lo(k,b);
   R L=inv(v,b,t)-sec(K,v,b,t)*inv(r,b,t);
   if(L.l<0)J=J-2*(i>0?prob(w,b,t):1-prob(w,b,t))*prob(v,1,t)*frac(b,plusK(v,1,t))*pos(0-L);
 }
 J=pos(J);
 return overlap?lo(J,clip):J;
}
// Tie comparison. H and X store the optional tangent correction.
R T(R w,R b,R t,R ee){bool cap=w.h>=b.l;
 if(w.l>=b.h)return 0;
 w.h=min(w.h,b.h);b.l=max(b.l,w.l);
 R U=1-t*w*w,V=4*U-t*t*w*w*(1-w*w),W=4*U-t*t*w*w*(b*b-w*w);
 check(V.l>0&&W.l>0);
 R out=0-1+(w*w+(1-w*w)*U*U/V)/b+(1+b)*4*U*U*U/(V*W);
 R A[2],B[2],D[2],Y[2],H[2],X[2];int n=0;
 for(int i:{1,-1}){
  R r=i*w;
  R k=i>0?plusK(w,1,t):km(w,1,t),v=i>0?plusK(w,b,t):km(w,b,t);
  R p=i>0?prob(w,1,t):1-prob(w,1,t);
  out=out-corr(r,b,k,t,p);
  R u=km(v,1,t),Z=inv(r,b,t);
  R a=r*(2-t*(b+w*w))/(4*b);
  R M=(Z*(2+t*(b*b-k*k-k*v-v*v))+v*(2-t*(b+v*v)))/(4*b);
  R alpha=a*(1-prob(v,1,t))+p*M;A[n]=pos(alpha);
  Y[n]=u;
  R C=lo(k,b);
  R h=km(C,b,t);
  D[n]=mean(u,h);
  B[n]=0;
  if(k.l<b.h){
   R L=inv(0-v,b,t)+sec(0-C,0-v,b,t)*Z;
   R P=p*(1-prob(C,b,t));
   if(alpha.h<0&&k.h<b.l){
     P=(i>0?prob(w,b,t):1-prob(w,b,t))*(1-prob(v,1,t));
     H[n]=(0-alpha)*frac(b,h)*(2-frac(b,h));
     X[n]=lo(b,2*b*h/(b+h));
   }
   B[n]=2*P*pos(L);
  }
  n++;
 }
 R q;
 for(R a0:{ee,D[0],D[1],X[0],X[1]}){R e=lo(ee,a0);
  R L=0;
  for(int j:{0,1})L=L+B[j]*frac(e,D[j])-A[j]*gain(e,Y[j])+H[j]*pos(e-X[j]);
  q=lo(q,L);
 }
 return cap?lo(0,out+q):out+q;
}
}
