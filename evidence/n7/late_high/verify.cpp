#define U3WEAK_PROBE
#include "../u3weak/verify.cpp"
#include <cstdio>
namespace promote{
using namespace uw;
using P=std::array<R,7>;
R leading(R x,R y,R w,R t){
 R E=(3*x*x+4*y*y)/16;
 R V=(y+x/2)*(y+x/2)/4;
 R J=t*(3*(1-V)/4+w*(1+w)/2);
 return (3-w-(1+(3-J)*E)/w)/4;
}
G remain(P a,int j){
 auto [x,y,w,t,c,d,e]=a;
 A b={x,y,1,w,c,d};
 if(j)std::swap(b[2],b[3]);
 if(j>=2)std::swap(b[0],b[5]);
 if(j==3)b[5]=e=0;
 G z=Engine{b,t,e}.get(half(b[0]),1,1);z.d[0]=half(z.v);
 if(j==3){z.d[5]=0;z.de=0;}
 if(j>=2)std::swap(z.d[0],z.d[5]);
 return z;
}
int dim;
bool test(P b){
 auto [x,y,w,t,c,d,e]=b;
 P p=b;for(auto&u:p)u=pt((u.l+u.h)/2);
 G o=remain(p,0);
 G old=remain(b,0);
 R lead=leading(x,y,pt(w.l),t);
 R l=pt(lead.l),m=pt((mag(y,t)*mag(w,t)/4).l);
 if(w.h>=31*S/32){
    P a=b;a[2].h=S;
    G h=w.h==S?old:remain(a,0),f=remain(a,1);
    if((l+h.d[3]-f.d[2]).l>0)return true;
 }
 int rank=x.l>=S/64?2:3;
 for(int k=2;k>=1;k--){
    int j=k==2?rank:1;
    R base=(1-p[2])*l;
    if(k==2)base=base+(p[5]*p[5]-p[0]*p[0])*m;
    I cost=base.l+remain(p,j).g.l-o.g.h;
    if(cost<=0)continue;
    G g=remain(b,j);
    I loss=0;int choose=0;
    for(int i:{0,1,2,3,4,5,6}){
      R v=i==6?g.de-old.de:i==3?g.t-old.t:i==2?g.d[2]-old.d[3]-l:g.d[i]-old.d[i];
      if(k==2&&i==0)v=v-(x+p[0])*m;
      if(k==2&&i==5)v=v+(d+p[5])*m;
      I price=-(v*(b[i]-p[i])).l;
      if(price>loss){choose=i;loss=price;}
      cost-=price;
    }
    if(cost>0)return true;
    if(dim<0&&loss>0)dim=choose;
 }
 return false;
}
// Same stopped bounds and rivals as third_pair, on the 2^26 grid.
bool direct_tail(P b){
 auto [x,y,w,t,c,d,e]=b;
 B a=sorted7(B{x,y,w,c,d,e,t});
 e.l=min(d.l,e.h);
 R seq[]={y,1,w,c,d,e};
 I u[]={y.h,S,w.h,c.h,d.h,e.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 A best={a[3],a[4],a[5],1,a[2],a[1]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=loss(half(x),1,0,seq,t);
 if(low>val||lower(best,t)>val)return true;
 return lower({a[2],a[4],a[5],1,a[3],a[1]},t)>val||lower({a[2],a[3],a[5],1,a[4],a[1]},t)>val||lower({a[3],a[4],1,a[5],a[2],a[1]},t)>val;
}
I visits7,deep7,solved7;
int slab_id;
void probe(P b,int dep=0){
 auto &[x,y,w,t,c,d,e]=b;
 e.h=min(e.h,up(7*c.h+8*d.h,15));
 if(e.l>e.h)return;
 if(++visits7>50000000||dep>=64){
   printf("[FAIL] visits %lld depth %d",visits7,dep);
   for(R v:b)printf(" %.6f:%.6f",double(v.l)/S,double(v.h)/S);
   puts("");exit(1);
 }
 deep7=max<I>(deep7,dep);
 dim=-1;
 if((dep>=16&&slab_id==11&&direct_tail(b))||
    (dep>=7&&test(b))){++solved7;return;}
 int wt[]={5,6,10,2,8,6,2},k=0;
 for(int i=1;i<7;i++)if((b[i].h-b[i].l)*wt[i]>(b[k].h-b[k].l)*wt[k])k=i;
 if(dim>=0&&dep>=10)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 P a=b;a[k].h=b[k].l=mid;
 probe(a,dep+1);probe(b,dep+1);
}
}
#ifndef PROMOTE_7_TEST
int main(int argc,char**argv){
 using namespace promote;
 int id=-1;
 if(argc>1){
    char *end=nullptr;long n=strtol(argv[1],&end,10);
    check(argc==2&&end!=argv[1]&&!*end&&n>=0&&n<16);id=int(n);
 }
 for(int j=0;j<16;j++){
   if(id>=0&&j!=id)continue;
   R L(0,S/2),H(S/2,3*S/4),V(3*S/4,S),W(13*S/16,7*S/8),U(7*S/8,S);
   R x=j&8?R(S/4,S/2):R(0,S/4);
   P b{x,j&2?V:H,j&4?U:W,R(0,S),R(S/64,S/2),j&1?H:V,L};
   slab_id=j;visits7=deep7=solved7=0;probe(b);
   printf("[PASS] slab %d visits %lld leaves %lld depth %lld\n",j,visits7,solved7,deep7);fflush(stdout);
 }
 return 0;
}
#endif
