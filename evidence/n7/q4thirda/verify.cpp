#define N7_ORDERED_SUFFIX_HELPERS_ONLY
#include "../suffix_ordered/verify.cpp"
const R th=rational(6,5);
R credit(R h){
 return rational(h.l<5*S/32?68:h.l<5*S/16?64:h.l<6*S/16?62:h.l<7*S/16?54:h.l<8*S/16?48:h.l<9*S/16?43:h.l<10*S/16?34:h.l<11*S/16?20:0,1000);
}
R trailerCredit(R h){
 return rational(h.l<2*S/16?120:h.l<3*S/16?116:h.l<4*S/16?102:h.l<5*S/16?91:h.l<6*S/16?80:h.l<7*S/16?66:h.l<8*S/16?57:h.l<9*S/16?51:h.l<10*S/16?46:h.l<11*S/16?43:h.l<12*S/16?30:h.l<13*S/16?25:15,1000);
}

// Monotone endpoint enclosures in units of M.
R left(R a){return R(a.l,a.l);}
R right(R a){return R(a.h,a.h);}
R plusK(R v,R z,R t){return (v+z)/(2+t*v*(z-v));}
R plusP(R v,R z,R t){return (v+z)*(2+t*v*(z-v))/(4*z);}
R K(R v,R z,R t){
 if(v.l>=0)return R(plusK(left(v),left(z),right(t)).l,plusK(right(v),right(z),left(t)).h);
 return R(plusK(left(v),left(z),left(t)).l,plusK(right(v),right(z),right(t)).h);
}
R P(R v,R z,R t){
 if(v.l>=0)return R(plusP(left(v),right(z),left(t)).l,plusP(right(v),left(z),right(t)).h);
 return R(plusP(left(v),left(z),right(t)).l,plusP(right(v),right(z),left(t)).h);
}
using Group=std::array<R,5>;
R histHeight(R h){return trailerCredit(right(h));}
bool valid(Group p){
 auto [x,y,w,t,l]=p;
 R v=K(x/2,y,t),m=K(0-x/2,y,t),s=K(m,1,t),u=K(v,1,t),d=K(0-m,1,t);
 R r=K(0-s,w,t),h=K(0-u,w,t),twin=K(0-d,w,t);
 if(2*r.l>l.h)return true;
 R ph=P(x/2,y,t)*P(v,1,t)*P(0-u,w,t);
 R pr=P(0-x/2,y,t)*P(m,1,t)*P(0-s,w,t);
 R pt=P(0-x/2,y,t)*P(0-m,1,t)*P(0-d,w,t);
 R k=ratio(h,r),K0=big(twin/r,1);
 R C=histHeight(k*l),G=credit(l);
 // Strict h < r permits the left limit at a shared step endpoint.
 if(k.h==S) C=trailerCredit(R(l.h-1,l.h));
 R L=left(l);
 return (ph*C*(1-L*k)-pr*G*(1-L)-plus(pt-pr)*plus(1-L*K0)/8).l>=0;
}
void rec(Group p,bool lowerBand,int dep=0){
 if(lowerBand){
   p[1].h=min(p[1].h,p[2].h+S/32);
   p[2].l=max(p[2].l,p[1].l-S/32);
   if(p[1].l>p[1].h||p[2].l>p[2].h)return;
 }
 if(++nodes>10000000||dep>=74){
 printf("[FAIL] visits%lld depth%d",nodes,dep);
 for(auto a:p)printf(" %.7g..%.7g",double(a.l)/S,double(a.h)/S);puts("");exit(1);}
 deep=max<I>(deep,dep);
 if(valid(p)){leaves++;return;}
 int wt[]={3,3,7,1,4},i=0;
 for(int j=1;j<5;j++)if(wt[j]*(p[j].h-p[j].l)>wt[i]*(p[i].h-p[i].l))i=j;
 Group q=p;I mid=(p[i].l+p[i].h)/2;check(mid>p[i].l);
 p[i].h=mid;q[i].l=mid;
 rec(p,lowerBand,dep+1);rec(q,lowerBand,dep+1);
}

// Trailer and tie checks in units of the largest unused ability.
bool trailer(Box p){
 R h=p[0],u=p[1],v=p[2],t=p[3],w=1-h;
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
 R k=(1-t*h*h)/(2+t*h*w);
 R margin=score.s-trailerCredit(h);
 if(u.h<k.l && R0.a.h<0)
     margin=margin+plus(th-u/(1-u))*(0-R0.a);
 return margin.l>0;
}
// Twelve bins in the dissent magnitude, as in q4suffix/copy.md.
R cost(R k,R w,R a,R b,R t){
 R z=0;
 for(int j=0;j<12;j++){
   R s=j*(1-a)/24;
   R p=ratio(w*sq(plus(2*a-b+s*big(rational(1,2),1-2*t*a*b))),16*a*k*(1-a));
   p.h=p.l;
   R l=big(p,ratio(s,b));l.h=l.l;
   z=big(z,(j+1)*(1-l)*(1+l-2*p)/12);
 }
 return (1-a)*z/8;
}

Z N(Z j,Z b,R t){
 Z D=2-t*j*(1+j);
 return (1-j)*psq(b*D-1+j)/(16*b*D);
}
bool tie(Box p){
 R r=p[0],k=p[1],v=p[2],t=p[3];
 R a=1-(1-r)*(1-k),b=1-(1-a)*(1-v),w=plus(th*(1-k)-k);
 R G=(1-r)*credit(r);
 R price=big(cost(k,w,a,b,t),G/2);
 if(t.h>7*S/16&&b.h>13*S/16)return false;
 R gap=(1-r)*k,wide=(1-r)*(1-(1-k)*(1-v));
 R A=2+t*r*gap,D=2-t*r*(a+r),B=2+t*r*wide,E=2-t*r*(b+r),H=1-t*sq(r);
 R U=(a+b)*H*sq(H)/(A*B*D*E);
 R p1=wide*E/(4*b),dp=r*((2-t*sq(r))/(a*b)-t)/4;
 R J=r+gap*H/A,J1=r+wide*H/B;
 Z X=N(Z(J,J1,2*H/(A*B)),Z(b,a,-1),t),Y=N(Z(gap/D,wide/E,2*H/(D*E)),Z(b,a,-1),t);
 U=U+(1-p1)*X.s+p1*Y.s+dp*(Y.a-X.a);
 if(w.h==0)return (U+G).l>price.h;
 if(k.h>=S)return false;
 if(a.h>7*S/8){
    if(a.l<S/2)return false;
    R F=tied_score(r,k,a,b,v,t,true,true);
    return (k*(U+G-price)+w*F).l>0;
 }
 Z diff=N(Z(r,J,H/A),b,t);
 R loss=(a+r)*sq(H)/(4*A*D)+diff.s+D/(4*a)*(Y.a-X.a);
 R margin=U+G-price-w*loss/(1-k);
 if(margin.l>0)return true;
 R q=2-t*r*(1+r),s=(1-r)/q,D2=2-t*s*(b+s);
 R gain=(1-r)*q*plus(b-s)*sq(plus(a*D2-b+s))/(64*a*b*D2*(1-a));
 R q1=2+t*r*(1-r),s1=(1+r)/q1,D3=2-t*s1*(b+s1);
 R d=plus(b-s1);
 R extra=(1+r)*q1*d*(4*d+sq(plus(a*D3-b+s1))/(a*D3))/(64*b*(1-a));
 return (k*margin+w*(gain+extra)).l>0;
}
void walk(Box p,bool tied,int depth=0){
 R r=p[0],k=p[1],v=p[2],b=1-(1-r)*(1-v);
 if(!tied){
  p[1].h=min(p[1].h,p[2].h);
  p[2].l=max(p[2].l,p[1].l);
  p[2].h=min(p[2].h,up(7*p[1].h+8*S,15));
  p[3].h=min(p[3].h,((1-rational(1,16)/r)*128/325).h);

 }else{

  b=1-(1-b)*(1-k);
  p[3].h=min(p[3].h,((1-rational(1,8)/r)*256/575).h);
 }

 for(auto a:p)if(a.l>a.h)return;
 ++nodes;
 if(tied?tie(p):trailer(p)){
   ++leaves;deep=max<I>(deep,depth);return;
 }
 if(depth>=65||nodes>32000000){
   printf("[FAIL] depth %d visits%lld",depth,nodes);
   for(auto a:p)printf(" %.8f..%.8f",double(a.l)/S,double(a.h)/S);
   puts("");std::exit(1);
 }
 int weights[]={tied?7:4,tied?7:3,tied?4:2,tied?1:6};
 int j=0;I span=0;
 for(int i=0;i<4;i++){
    I v=weights[i]*(p[i].h-p[i].l);
    if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);
 Box q=p;p[j].h=mid;q[j].l=mid;
 walk(p,tied,depth+1);walk(q,tied,depth+1);
}

int main(){
 R w(0,S),t(0,S/4);
 for(int k:{-2,-1,0,1}){
   I count=0,accepted=0,height=0;
   for(int j=(k==0?2:4);j<32;j++){
     nodes=deep=leaves=0;
     R u(j*S/32,(j+1)*S/32);
     if(k<0)rec({R(0,S/2),R(S/2,S),k==-1?R(7*S/8,S):R(27*S/32,7*S/8),R(0,S),u},k==-2);
     else walk({u,w,k?R(0,rational(8,15).h):w,t},k);
     count+=nodes;
     accepted+=leaves;
     height=max(height,deep);
   }
   printf("[PASS] q4thirda %s visits %lld leaves %lld depth %lld\n",k==-2?"lower-band-mass":k<0?"mass":k?"tie":"trailer",count,accepted,height);
   fflush(stdout);
 }
}
