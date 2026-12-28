#define OPENING_TESTS
#include "../seven_first/high.cpp"
#include <ctime>
// Coordinates (x,r,w,c,d,e,t), actual second ability xr in strongest units.
struct FirstSwap:Weighted{
 R tangent(R X){
   R T=t*X,k=cut(t*(1-X)/(1-T),0,S);
   auto f=[](R T,R k){R A=1-T,D=4-k*T;return 1-A*(1+k)/D+k*A*(k-T)/sq(D);};
   return R(f(left(T),right(k)).l,f(right(T),left(k)).h);
 }
 I secant(Cube B,bool four){
   auto [x,r,w,c,d,e,T0]=B;
   t=T0;Dlt=1-r;
   tail[0]=1;tail[1]=w;tail[2]=c;tail[3]=d;tail[4]=e;
   R T=t*sq(x),m=point(S/2);
   R P=prob(r/2,1,T,1),Q=prob(m,r,T,1);
   R L=(1+1/r)*(8-T*(1+sq(r)))/32;
   R DD=2*(24-T*(2*sq(r)+7*r+2))/((8-T*r*(2+r))*(8-T*(2*r+1)));
   R DV=2*(8-T*(2*sq(r)+r+2))/((8+T*(1-sq(1-r)))*(8+T*(2*r-1)));
   R Rhi=right(r),Thi=right(T);
   I ans=(sq(x)*(1+r)/32*(1-Thi*(1+(1-Thi)*sq(Rhi))/4)).l;
   high=four;
   if(high){
     check(w.l>0);
     R s=tangent(sq(x*bias(m,r,T,1))),f=tangent(sq(x*bias(m,r,T,-1)));
     R split=DD*sq(x)*(bias(r/2,1,T,-1)+bias(m,r,T,-1));
     ans=((2*s*point(ans)-plus(s-f)*(1-Q)*split)/(2*w)).l;
   }
   for(int i:{1,-1}){
     R u=x*bias(m,r,T,i),v=x*bias(r/2,1,T,i),du=x*(i==1?DV:DD);
     R old=i==1?Q:1-Q,now=i==1?P:1-P;
     for(int j:{1,-1}){
      int g=i<0?1:(j>0?3:-1);
      R a=bias(u,1,t,j),b=bias(v,1,t,j);
      R p=prob(u,1,t,j),q=prob(v,1,t,j);
      R slope=(1-t*mean(a,b)*(1-j*(u+v)))/mean(D(j*u,1,t),D(j*v,1,t));
      R dv=j*du*slope;
      R dp=j*du*(2+t*(1-sq(u)-u*v-sq(v)))/4;
      R dm=meet(now*dp-i*L*p,old*dp-i*L*q);
      R J=old*sq(D(j*u,1,t))/4,JJ=now*sq(D(j*v,1,t))/4;
      ans+=go({a,b,dv},{old*p,now*q,dm},1,g,J,JJ);
     }
   }
   return ans;
 }
};
namespace bounds {
bool opening(B b){
 auto [x,y,w,c,d,e,t]=b;
 e.l=min(e.h,d.l);
 R seq[]={y,1,w,c,d,e};
 I h[]={y.h,S,w.h,c.h,d.h,e.h};
 I ub=up(x.h,4)+future(x.h/2,t.l,h,6);
 B r=sorted7(b);
 A ado={r[3],r[4],r[5],1,r[2],r[1]};
 I f=lower(ado,t,4);
 if(f>ub)return true;
 ub-=loss(half(x),1,0,seq,t);
 if(f>ub||lower5(ado,t)>ub||lower(ado,t)>ub)return true;
 return lower({r[3],r[4],1,r[5],r[2],r[1]},t)>ub
   ||lower({r[2],r[4],r[5],1,r[3],r[1]},t)>ub
   ||lower({r[2],r[3],r[5],1,r[4],r[1]},t)>ub
   ||lower({r[4],r[5],1,r[3],r[2],r[1]},t)>ub
   ||lower({r[3],r[5],1,r[4],r[2],r[1]},t)>ub;
}
}
bool direct3(Cube b){
 b[1]=b[0]*b[1];
 bounds::B r;for(int i=0;i<7;i++)r[i]=bounds::R(4*b[i].l,4*b[i].h);
 return bounds::opening(r);
}
bool prune(Cube&b,int s){
 auto& c=b[3];auto& d=b[4];auto& e=b[5];
 auto asc=[](R&l,R&h){l.h=min(l.h,h.h);h.l=max(h.l,l.l);};
 asc(e,d);if(s==0){asc(d,c);asc(e,d);}
 if(s==1){asc(e,c);asc(c,d);asc(e,c);}
 if(s==2){asc(c,e);asc(e,d);asc(c,e);e.h=min(e.h,up(7*c.h+8*d.h,15));}
 for(auto a:b)if(a.l>a.h)return true;
 return false;
}
#ifndef SEVEN_THIRDINC_PROBE
I visits,depth0,directs,swap4;
void walk(Cube b,int s,int dep=0){
 if(prune(b,s))return;
 if(++visits>90000000||dep>64){
     printf("[FAIL] %lld d%d",visits,dep);
     for(R a:b)printf(" %.7g..%.7g",double(a.l)/S,double(a.h)/S);
     puts("");exit(1);
 }
 depth0=max<I>(depth0,dep);
 FirstSwap ev{};
 if(ev.secant(b,true)>0){swap4++;return;}
 if(dep>=25&&direct3(b)){directs++;return;}
 const int W[]={4,4,3,2,1,1,1};
 int k=0;for(int r=1;r<7;r++)if((b[r].h-b[r].l)*W[r]>(b[k].h-b[k].l)*W[k])k=r;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 Cube a=b;a[k].h=b[k].l=m;
 walk(a,s,dep+1);walk(b,s,dep+1);
}
// Split chart 10 at its original first two branch points. The
// upper-right quadrant then uses four closed equal ratio slabs.
void part10(int piece){
 R u(0,S);
 Cube b={R(2*S/3,S),R(S/2,S),R(7*S/8,S),R(3*S/4,S),u,u,u};
 visits=depth0=directs=swap4=0;
 check(!prune(b,1));
 if(!piece){
    b[1].h=3*S/4;
    walk(b,1,1);
 }else{
    b[1].l=3*S/4;
    check(!prune(b,1));
    I mid=(b[0].l+b[0].h)/2;
    if(piece==1)b[0].h=mid;
    else {
       b[0].l=mid;
       int j=piece-2;
       b[1].l=(12+j)*S/16;
       b[1].h=(13+j)*S/16;
    }
    walk(b,1,2);
 }
 printf("[PASS] chart10.%d visits%lld depth%lld direct%lld four%lld cpu%.1f\n",piece,
        visits,depth0,directs,swap4,double(clock())/CLOCKS_PER_SEC);fflush(stdout);
}

void chart(int j,bool onlyLeft=false){
 if(j==10&&!onlyLeft){
    for(int piece=0;piece<6;piece++)part10(piece);
    return;
 }
 R u(0,S);int p=j/3,q=p%4,s=j%3;
 visits=depth0=directs=swap4=0;
 Cube box={R(2*S/3,S),R(S/2,S),R((7-p/4)*S/8,(8-p/4)*S/8),
           R(q*S/4,(q+1)*S/4),u,u,u};
 if(onlyLeft){
    check(!prune(box,s));
    box[1].h=3*S/4;
 }
 walk(box,s,onlyLeft?1:0);
 printf("[PASS] chart%d%s visits%lld depth%lld direct%lld four%lld cpu%.1f\n",j,onlyLeft?" left":"",
        visits,depth0,directs,swap4,double(clock())/CLOCKS_PER_SEC);fflush(stdout);
}

int main(int argc,char**argv){
 if(argc==1){
    for(int j=0;j<12;++j)chart(j);
 }else{
    char* end=nullptr;
    long j=strtol(argv[1],&end,10);
    if(argc==3&&argv[1][0]=='1'&&argv[1][1]=='0'&&!argv[1][2]&&
       argv[2][0]>='0'&&argv[2][0]<='5'&&!argv[2][1]){
       part10(argv[2][0]-'0');
       return 0;
    }
    if(argc!=2&&(argc!=3||argv[2][0]!='L'||argv[2][1]))return 1;
    if(end==argv[1]||*end||j<0||j>=48)return 1;
    chart(int(j),argc==3);
 }
}
#else
int main(){
 int s;
 while(scanf("%d",&s)==1){
   Cube b;for(R&a:b)if(scanf("%lld%lld",&a.l,&a.h)!=2)return 1;
   check(!prune(b,s));
   FirstSwap m{};
   const I a=m.secant(b,false),f=b[2].l>=S/4?m.secant(b,true):-S*100;
   printf("%lld %lld %d\n",a,f,int(direct3(b)));
 }
}
#endif
