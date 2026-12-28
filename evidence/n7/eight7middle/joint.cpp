// Adapted from q4credit/joint.cpp for a <= k/2 <= b.
#define N7_ORDERED_SUFFIX_HELPERS_ONLY
#include "../suffix_ordered/verify.cpp"

using B=std::array<R,6>;
R th=rational(5,4);
R pt(I x){return R(x,x);}
R l(R x){return pt(x.l);}
R hi(R x){return pt(x.h);}
R credit(R h){
 return rational(h.l<3*S/16?80:h.l<6*S/16?61:h.l<7*S/16?58:h.l<8*S/16?55:h.l<9*S/16?48:h.l<10*S/16?38:h.l<11*S/16?20:0,1000);
}
R neg(R s,R t){return (1-s)/(2-t*s*(1+s));}
R pos(R s,R t){return (1+s)/(2+t*s*(1-s));}
R dn(R s,R t){return 2-t*s*(1+s);}
R dp(R s,R t){return 2+t*s*(1-s);}
// Trailer contribution divided by 1-h, less its required credit.
R margin(R h,R u,R v,R t){
 if(h.l<S/8 && (v.h-v.l>S/4||u.h-u.l>S/4||h.h-h.l>S/16))return -1;
 R w=1-h;
 Z y(u,v,1),z(v,u,-1);
 Z X=h+w*y,W=h+w*z;
 Z D=2+t*h*w*y;
 Z R0=(sq(1+t*h)*w*sq(y)+2*y*(h*h*h*t*(t-2)+3*h+2)-4*(1+h)*(1-t*h*h))/(16*X*D);
 Z J=(1-t*h*h)*y/D;
 Z j=h+w*J;
 Z E=2+t*j*w*(1-J);
 Z loss=(1-J)*(1+t*j)/E-(1-z);
 Z m=(X+h)*D*(1+j)*E/(64*X*W);
 Z score=y*R0+psq(loss)*m;

 R out=score.s;
 if(u.h<(S*5/9)+1)out=out+plus(th-u/(1-u))*plus(0-R0.a);
 // The second evaluation uses T(u)+v[T] before the lambda increment.
 R N=sq(1+t*h)*w,F1=2*(h*h*h*t*(t-2)+3*h+2),F0=4*(1+h)*(1-t*h*h);
 R z0=2*h,z1=w*(2+t*sq(h)),z2=t*h*sq(w);
 R numerator=z0*(N*(v+u)+F1)+z1*F0+z2*F0*(v+u)+(z1*N-z2*F1)*u*v;
 R xx=1-w*(1-u),yy=1-w*(1-v);
 R Tv=(N*sq(u)+F1*u-F0)/(16*xx*D.a);
 R ratioY=ratio(l(v),1-l(w)*(1-l(v)));
 R deltaT=plus(numerator)*ratioY/(16*xx*D.a*D.b);
 R lam=1;
 if(u.l*9<5*S)lam=lesser(1,u/(1-lesser(u,rational(5,9)))+1-th);
 R improved=deltaT+big(Tv,lam*Tv)+(psq(loss)*m).s;
 out=big(out,improved);
 return out-credit(h);
}
I cnt=0;


int wt[]={6,2,4,2,5,5};
void visit(B p,int dep=0){
 // s,q denote the third magnitudes alpha,beta. k=M/c0, T=M^2.
 auto &[s,q,k,T,u,v]=p;
 s.l=max(s.l,q.l); s.h=min(s.h,pos(rational(3,4),l(T)).h);
 if(s.l>s.h)return;
 // Lower bound on the input magnitude before the third ballot.
 R vm=plus(2*s-1)/(1-T*s*(1-s));
 q.h=min({q.h,s.h,neg(l(vm),hi(T)).h});
 if(q.l>q.h)return;
 vm=big(vm,plus(s-q));
 R H(neg(hi(s),l(T)).l,neg(l(s),hi(T)).h),J0(pos(l(q),hi(T)).l,pos(hi(q),l(T)).h);
 k.h=min(k.h,(1/J0).h);
 u.h=min(u.h,v.h);v.l=max(u.l,v.l);
 if(k.h<k.l||u.l>u.h||v.l>v.h)return;
 // Intersect a <= k/2 <= b in both charts.
 if(u.l>0)k.l=max(k.l,(l(u)/hi(rational(1,2)-(1-l(u))*H)).l);
 if((rational(1,2)-(1-hi(v))*H).l>0) k.h=min(k.h,(hi(v)/l(rational(1,2)-(1-hi(v))*H)).h);
 if(k.h<k.l)return;
 R h=k*H,w=1-h;
 if(w.l>0){
   R med=ratio(k*(rational(1,2)-H),w);
   u.h=min(u.h,med.h);v.l=max(v.l,med.l);
   if(v.l>v.h||u.l>u.h)return;
 }
 v.h=min(v.h,(u+(1-u)*rational(8,15)).h);
 u.h=min(u.h,v.h);
 if(u.l>u.h||v.l>v.h)return;
 R a=1-w*(1-u),b=1-w*(1-v),t=T/sq(k),J=lesser(k*J0,1);
 a.l=max(a.l,(k*rational(1,8)/(1-rational(21,32)*T)).l);
 a.h=min(a.h,(k/2).h);b.l=max(b.l,(k/2).l);
 b.l=max(a.l,b.l);a.h=min(a.h,b.h);
 if(a.l>a.h||b.l>b.h)return;
 if(++cnt>=120000000||dep>=61){
   printf("[FAIL] dep %d",dep);for(auto e:p)printf(" %.7g:%.7g",double(e.l)/S,double(e.h)/S);puts("");exit(1);
 }
 
 R out=margin(h,u,v,t);
 // An upper bound on p_J/p_h using the posterior mass ratio.
 vm=l(vm);R F=(1-l(T)*vm*l(s))/(1+l(T)*vm*plus(l(s)-vm));
 R mass=ratio(q,s)*sq(F)*(1+q)*dp(q,T)/((1-s)*dn(s,T));
 // Probability of unit dissent divided by 1-h. Here J >= a, possibly J < b.
 R A=lesser(ratio(1-J,w),1-u)*dn(J,t)/4;
 R Y(neg(hi(J),l(t)).l,neg(l(J),hi(t)).h);
 R Z=ratio(Y,b),DD=2-t*Y*(b+Y);
 R P=ratio(plus(th*(1-u)-u)*sq(plus(a*DD-b+Y)),8*a*DD*w*u*(1-u));
 P.h=P.l;
 // Maximize the final quadratic over feasible dissent outputs.
 R Y1=big(P,Z);Y1.h=Y1.l;
 R cost=mass*A*(1-Y1)*(1+Y1-2*P)/4;
 if(out.l>cost.h){++leaves;deep=max<I>(deep,dep);return;}
 int j=0;for(int i=1;i<6;i++)if(wt[i]*(p[i].h-p[i].l)>wt[j]*(p[j].h-p[j].l))j=i;
 I m=(p[j].h+p[j].l)/2;check(m>p[j].l);
 B r=p;r[j].h=p[j].l=m;
 visit(r,dep+1);visit(p,dep+1);
}
int main(int argc,char**argv){
 int first=0,last=13;
 if(argc==2){
    char* end;
    long i=std::strtol(argv[1],&end,10);
    if(end==argv[1]||*end||i<first||i>last)return 2;
    first=last=int(i);
 }else if(argc!=1)return 2;
 I count=0,accepted=0,depth=0;
 for(int i=first;i<=last;i++){
    cnt=deep=leaves=0;
    visit({R(i*S/16,(i+1)*S/16),R(0,S/2),R(S,2*S),R(0,S),R(0,S),R(0,S)});
    printf("[PASS] joint slab %d visits %lld leaves %lld depth %lld\n",i,cnt,leaves,deep);
    std::fflush(stdout);
    count+=cnt;accepted+=leaves;depth=max(depth,deep);
 }
 if(first!=last)printf("[PASS] joint total visits %lld leaves %lld depth %lld\n",count,accepted,depth);
}
