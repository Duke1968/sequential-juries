#define N7_ORDERED_SUFFIX_HELPERS_ONLY
#include "../suffix_ordered/verify.cpp"
const R theta0=rational(23,20),gamma0=rational(13,8);
R prob(R v,R y,R t){return (y+v)*(2+t*v*(y-v))/(4*y);}
R step0(R v,R y,R t){return (y+v)/(2+t*v*(y-v));}
R credit(R h){return h.l<17*S/32?rational(9,200):h.l<9*S/16?rational(1,25):h.l<19*S/32?rational(7,200):h.l<5*S/8?rational(1,50):h.l<21*S/32?rational(3,200):h.l<11*S/16?rational(1,200):R(0);}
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
 if(h.l>=13*S/16)return margin.l>0;
 R A=X.a,B=W.a;
 R frac=h.h<=9*S/16?rational(9,50):h.h<=19*S/32?rational(11,50):h.h<=5*S/8?rational(1,4):h.h<=21*S/32?rational(5,16):rational(2,5);
 R price=1-ratio(plus(theta0*(1-u)-u)*sq(plus(2*A-B))*rational(9,10),8*u*A*w*(1-u));
 return margin.l>(frac*price/8).h;
}
bool probabilities(Box p,int which){
 R m=p[0],g=p[1],t=p[2];
 R s=step0(m,1,t),d=step0(0-m,1,t);
 if(which==2){
   R h=step0(0-s,g,t),J=step0(d,g,t);
   if(J.l>=S)return true;
   R M=prob(0-m,1,t)*prob(d,g,t)*plus(1-J);
   R B=prob(m,1,t)*prob(0-s,g,t)*(1-h);
   return M.h<(B*(h.l<=9*S/16?rational(9,50):h.l<=19*S/32?rational(11,50):h.l<=5*S/8?rational(1,4):h.l<=21*S/32?rational(5,16):rational(2,5))).l;
 }
 R r=step0(0-s,g,t);
 R bound=15*r/4-rational(109,100);
 if(bound.l>=S)return true;
 return (prob(0-m,1,t)*prob(0-d,g,t)).h<(bound*prob(m,1,t)*prob(0-s,g,t)).l;
}
bool tie20(Box p){
 R r=p[0],k=p[1],v=p[2],t=p[3];
 R a=1-(1-r)*(1-k),b=1-(1-a)*(1-v);
 R w=plus(theta0*(1-k)-k);
 R B=tied_score(r,k,a,b,v,t,false);
 if(B.l<=0)return false;
 R mul=lesser(1,15*r/4-rational(109,100));
 R len=lesser(1-a,lesser(rational(7,16),r-rational(1,8)));
 R G=(1-r)*credit(r);
 mul=mul*(1-7*t/16);
 R reduction=sq(len)/(4*a*b);
 if(w.h==0)return (B+G).l>(mul*len*big(1-reduction,2*reduction)/8).h;
 if(k.h>=S)return false;
 R D=tied_score(r,k,a,b,v,t,true);
 R margin=k*B+w*D;
 if(r.h>9*S/16&&margin.l<=0)return false;
 R scale=mul*ratio(len,1-a);
 R f=k*(1-a)/8,g=w*sq(plus(2*a-b))/(64*a);
 R slack=plus(f-g*rational(4,5));
 R cost=scale*lesser(slack,big(slack-f*reduction,2*f*reduction));
 return (margin+k*G).l>cost.h;
}
void walk(Box p,int which,int depth=0){
 ++nodes;
 if(which==0){
    p[1].h=min(p[1].h,p[2].h);
    p[2].l=max(p[2].l,p[1].l);
    p[3].h=min(p[3].h,(2*(1-rational(3,8)/p[0])/(rational(7,8)*(gamma0+rational(7,8)))).h);
 }else if(which>=2)p[2].h=min(p[2].h,(1/sq(p[1])).h);
 else p[3].h=min(p[3].h,(2*(1-rational(7,16)/p[0])/(rational(3,4)*(gamma0+rational(3,4)))).h);
 for(auto a:p)if(a.l>a.h)return;
 if(which==0?trailer(p):which==1?tie20(p):probabilities(p,which)){
   ++leaves;deep=max<I>(deep,depth);return;
 }
 if(depth>=64 ||nodes>700000000){
   printf("[FAIL] enclosure %d depth %d, %lld visits",which,depth,nodes);
   for(auto a:p)printf(" %.8f..%.8f",double(a.l)/S,double(a.h)/S);
   puts("");std::exit(1);
 }
 int weights[]={which==0?4:11,which==0?3:7,which>=2?6:3,which==0?6:2};
 int j=0;I span=0;
 for(int i=0;i<4;i++){
    I v=weights[i]*(p[i].h-p[i].l);
    if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);
 Box q=p;p[j].h=mid;q[j].l=mid;
 walk(p,which,depth+1);walk(q,which,depth+1);
}
// 1 checks probabilities and the trailer. 2 and 3 check the tie bands below and above 5/8.
int main(int argc,char **argv){
 int whichBand=0;
 if(argc>1){if(argc!=2 || argv[1][0]<'1' || argv[1][0]>'3' || argv[1][1])return 2;whichBand=argv[1][0]-'0';}
 R t(0,(1/sq(gamma0)).h),g(13*S/8,7*S/4),w(0,S);
 for(int which:{2,3,0,1}){
   if(whichBand && (which==1?whichBand==1:whichBand!=1))continue;
   leaves=deep=nodes=0;
   if(which>=2)walk({which==2?R(15*S/64,3*S/4):R(0,S/2),g,t,0},which);
   else if(which==0){for(int i=12;i<32;i++)walk({R(i*S/32,(i+1)*S/32),w,w,t},0);}
   else {for(int i=14;i<32;++i){if((whichBand==2&&i>=20)||(whichBand==3&&i<20))continue;walk({R(i*S/32,(i+1)*S/32),w,w,t},1);
 }}
   printf("[PASS] suffix check %d leaves %lld depth %lld\n",which,leaves,deep);std::fflush(stdout);
 }
}
