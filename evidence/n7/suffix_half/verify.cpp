#define N7_ORDERED_SUFFIX_HELPERS_ONLY
#include "../suffix_ordered/verify.cpp"
const R theta0=rational(6,5);
R credit(R h){return h.l<3*S/8?rational(5,64):h.l<S/2?rational(1,16):h.l<9*S/16?rational(13,256):h.l<5*S/8?rational(5,128):h.l<11*S/16?rational(1,64):R(0);}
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
 R margin=score.s-credit(h);
 if(u.h<k.l && R0.a.h<0)
     margin=margin+plus(theta0-u/(1-u))*(0-R0.a);
 return margin.l>0;
}
bool tie(Box p){
 R r=p[0],k=p[1],v=p[2],t=p[3];
 R a=1-(1-r)*(1-k),b=1-(1-a)*(1-v);
 R w=plus(theta0*(1-k)-k);
 R B=tied_score(r,k,a,b,v,t,false,r.l<3*S/8);
 if(B.l<=0)return false;
 R len=lesser(1-a,lesser(rational(1,2),r));
 R G=(1-r)*credit(r),mul=1-3*t/8;
 R reduction=sq(len)/(4*a*b);
 if(w.h==0)return (B+G).l>(mul*len*big(1-reduction,2*reduction)/8).h;
 if(k.h>=S)return false;
 R D=tied_score(r,k,a,b,v,t,true,r.l<3*S/8);
 R margin=k*B+w*D;
 if(r.h>S/2&&margin.l<=0)return false;
 R scale=mul*ratio(len,1-a);
 R f=k*(1-a)/8,g=w*sq(plus(2*a-b))/(64*a);
 R slack=plus(f-g*rational(3,4));
 R cost=scale*lesser(slack,big(slack-f*reduction,2*f*reduction));
 if((margin+k*G).l>cost.h)return true;
 // Small a-r. Charge the fifth observation and the change in the last gain directly.
 if(r.h<=3*S/8&&k.h<=S/4&&a.h<S/2){
    R Dp=2+t*r*(a-r),Dm=2-t*r*(a+r);
    R j=r+(1-t*sq(r))*(1-r)*k/Dp;
    R jm=(1-r)*k/Dm;
    R H=(a+r)*sq(1-t*sq(r))/(4*Dp*Dm);
    R C=H+(1-r)*plus(2*b-1+j)/(16*b*(2-t*j*(1+j)))
         +sq(plus(2*b-1+jm))/(32*a*b*(2-2*t));
    R X=(1-r)*C/(1-a);
    if((B+G-w*X).l>(slack.h==0?0:(scale*(1-a)/8).h))return true;
    R q=2-t*r*(1+r),s=(1-r)/q,D2=2-t*s*(b+s);
    R Y=(1-r)*q*plus(b-s)*sq(plus(a*D2-b+s))/(64*a*b*D2*(1-a));
    if((k*(B+G-w*X)+w*Y).l>cost.h)return true;
 }
 return false;
}
void walk(Box p,bool tied,int depth=0){
 if(!tied){
  p[1].h=min(p[1].h,p[2].h);
  p[2].l=max(p[2].l,p[1].l);
  p[3].h=min(p[3].h,((1-rational(1,8)/p[0])*32/105).h);
 }else{
  p[3].h=min(p[3].h,((1-rational(1,4)/p[0])*8/21).h);
 }
 for(auto a:p)if(a.l>a.h)return;
 ++nodes;
 if(tied?tie(p):trailer(p)){
   ++leaves;deep=max<I>(deep,depth);return;
 }
 if(depth>=65||nodes>90000000){
   printf("[FAIL] depth %d visits%lld",depth,nodes);
   for(auto a:p)printf(" %.8f..%.8f",double(a.l)/S,double(a.h)/S);
   puts("");std::exit(1);
 }
 int weights[]={tied?11:4,tied?7:3,tied?3:2,tied?2:6};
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
int main(int argc,char**argv){
 int first=4,last=31;
 if(argc==2){
   char *end;long l=strtol(argv[1],&end,10);
   if(end==argv[1]||*end||l<4||l>31)return 2;
   first=last=l;
 }else if(argc!=1)return 2;
 R w(0,S),t(0,S/4);
 for(int j=first;j<=last;j++){
    R u(j*S/32,(j+1)*S/32);
    for(int k=0;k<=int(j>=8);k++){
      nodes=deep=leaves=0;
      walk({u,w,k?R(0,rational(8,15).h):w,t},k);
      printf("[PASS] slab%d check%d visits%lld leaves%lld depth%lld\n",j,k,nodes,leaves,deep);fflush(stdout);
    }
 }
}
