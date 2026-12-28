#define BCA1_PROBE
#include "../v3b1/verify.cpp"

namespace conditional{using namespace vs;
R act(R w,R b,R t,int i){
 // Here w=z*b. Only the active formula is required.
 R r=i*w,k=i>0?plusK(w,1,t):km(w,1,t);
 R p=i>0?prob(w,1,t):1-prob(w,1,t);
 R Z=t*w*w;
 R V=(1+b*b)*(2-Z)+2*b*(1-Z)-(1+b)*r*(2-Z-t*b)-2*w*w;
 R J=(1-Z)*(1-Z)*V/(4*b*den(r,1,t)*den(r,b,t))-corr(r,b,k,t,p);
 if(k.l<b.h){
   R v=i>0?plusK(w,b,t):km(w,b,t),K=lo(k,b);
   R L=inv(v,b,t)-sec(K,v,b,t)*inv(r,b,t);
   if(L.l<0)J=J-2*(i>0?prob(w,b,t):1-prob(w,b,t))*prob(v,1,t)*frac(1,plusK(v,1,t))*pos(0-L);
 }
 
 J=pos(J);
 return J;
}

}
namespace guide{
I visits=0,depth=0;
constexpr int C=6;
void tree(R z,R b,R t,int d,int key){
 ++visits;depth=max<I>(depth,d);
 R r=z*b;
 R E=pt(S>>C);
 R l=key==0 ? vs::T(r,b,t,b) - (z*z-4)/16+E
          : key==1?conditional::act(r,b,t,1) - (6-4*z-2*z*z)/16+t*z/3+E:
 conditional::act(r,b,t,-1) - (6+4*z-2*z*z)/16+t*z/2+E;
 if(l.l>=0)return;
 if(d>50||visits>6000000){
  printf("[FAIL] case %d %lld d%u",key,visits,d);
  for(R v:{z,b,t,l})printf(" %.6f-%.6f",v.l/double(S),v.h/double(S));
  puts("");exit(1);
 }
 auto w=[](R a){return a.h-a.l;};
 R* p=&z;
 if(2*w(b)>w(z))p=&b;
 if(w(t)>2*w(z)&&w(t)>4*w(b))p=&t;
 I m=(p->l+p->h)/2,h=p->h;p->h=m;
 tree(z,b,t,d+1,key);
 p->l=m;p->h=h;
 tree(z,b,t,d+1,key);
}
void go(int k){
 visits=depth=0;
 tree(R(0,S),R(S/16,S),R(0,3*S/4),0,k);
 printf("[PASS] suffix %d %lld nodes %lld depth\n",k,visits,depth);fflush(stdout);
}
}
namespace mix2{
using lab::Old;
using uw::G;
using uw::Engine;
using Id=std::array<int,6>;
int dim;
I nodes,depth,swaps,centers,sorts;
bool trim(B&b){
 auto &[x,y,w,a,c,e,t]=b;
 x.h=min(x.h,max(y.h,2*S/3+1));
 if(x.l>2*S/3)y.l=max(x.l,y.l);
 if(x.l>x.h||y.l>y.h)return false;
 R m=km(half(x),y,t),u=plusK(m,1,t);
 a.l=max(a.l,km(u,w,t).l);
 return a.l<=a.h;
}
// Pull the gradient back to the incumbent's variable order.
G score(B a,Id id,bool third){
 R t=a[6];
 G o=third?Old{{a[id[0]],a[id[1]],1,a[id[2]],a[id[3]],a[id[4]]},t,a[id[5]]}.go():
 ex::Tree{{a[id[0]],a[id[1]],a[id[2]],1,a[id[3]],a[id[4]]},t,a[id[5]]}.go();
 G z=o;for(int j=0;j<5;j++)z.d[id[j]]=o.d[j+(j>=(third?2:3))];
 z.d[id[5]]=o.de;return z;
}
bool swap34(B b){
 auto [x,y,w,c,d,e,t]=b;
 if(w.l<7*S/8)return false;
 R h(w.l,S),q=half(x);
 R terms[2];
 int ind=0;
 for(int i:{1,-1}){
   R v=i>0?plusK(q,y,t):km(q,y,t),X=v*v,V=t*X,U=1-V;
   R D=4-V*lo(1,t*(1-X)/U);
   R D0=4-V*lo(1,t*(w*w-X)/U);
   R lead=1-(X+(1-X)*U/D)/w-(1+w)*4*U/(D*D0);
   R ans=0;
   for(int j:{1,-1}){
     R s=j>0?plusK(v,h,t):km(v,h,t),z=j>0?prob(v,h,t):1-prob(v,h,t);
     R dp=j*v*(2-t*(X+h*h))/(4*h*h);
     R Z=den(j*v,h,t),du=0-2*U/(Z*Z);
     auto g=Engine{{x,y,h,h,c,d},t,e}.get(s,3,1+j*(1+i));
     ans=ans+dp*g.g+z*(g.d[3]+du*g.v);
   }
   terms[ind++]=lead+ans;
 }
 return mix(prob(q,y,t),terms[0],terms[1]).l>0;
}

namespace extras{
R act(R w,R b,R t,int i){
 if(w.l>=b.h)return i<0?vs::leader(w,b,t):R(0);
 if(i>0&&w.h>=b.l)return 0;
 auto f=[&](R z){R x=(6-i*4*z-2*z*z)/16-t*z/(i>0?3:2)-pt(S/64);return pos(x);};
 R z=lo(1,w/b),h=lo(f(pt(z.l)),f(pt(z.h)));
 if(i<0&&w.h>=b.l)h=lo(h,vs::leader(R(max(w.l,b.l),w.h),b,t));
 return h;
}
bool sorting(B b){
 auto [x,y,w,a,c,e,t]=b;
 
 R beta=lo(1,a/c),T=t*c*c;
 R q=half(x);
 R ans=0;
 for(int i:{1,-1}){
   R v=i>0?plusK(q,y,t):km(q,y,t);
   R pa=i>0?prob(q,y,t):1-prob(q,y,t);
   for(int j:{1,-1}){
     R u=j>0?plusK(v,1,t):km(v,1,t);
     if(u.l>=w.h)continue;
     R m=pa*(j>0?prob(v,1,t):1-prob(v,1,t));
     R p=prob(u,w,t);
     for(int k:{-1,1}){
       int g=1+k*(1+j*(1+i));
       if(g==4)continue;
       R v4=k>0?plusK(lo(u,w),w,t):km(u,w,t);
       if(v4.l>=c.h||(g==0&&v4.l>=a.h))continue;
       R r=lo(v4/c,1),h;
       if(g==0){
         R z=pt((v4/(hi(e,a))).l);
         h=(z*z-4)/16-pt(S/64);
       }
       else {
          if(beta.l>=S)continue;
          h=act(r,beta,T,g<0?1:-1);
       }
       ans=ans+m*(k>0?p:1-p)*h;
     }
   }
 }
 return ans.l>0;
}
}
bool tests(B b){
 if(b[4].h<=13*S/16&&b[3].l>=S/16&&(b[6]*b[4]*b[4]).h<=3*S/4&&extras::sorting(b)){sorts++;return true;}
 dim=-1;
 
 if(b[2].h>S*31/32&&b[4].h<=3*S/4&&swap34(b)){swaps++;return true;}
 B p=b;for(auto&v:p)v=pt((v.l+v.h)/2);
 int z[]={0,1,2,4};
 std::sort(z,z+4,[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 int h=z[3],u=z[0],v=z[1],w=z[2],L=b[5].l>=S/16&&p[5].l>p[3].l?5:3,D=8-L;
 Id org={0,1,2,3,4,5};
 G o=score(p,org,true),O;bool ready=false;
 I best=-(1LL<<48);
 for(int j:{0,1,2}){
   Id id[]={{v,w,h,u,L,D},{v,w,h,u,L,D},{0,1,2,4,L,D}};
   bool third=j>0;
   if(third&&b[id[j][2]].l<7*S/8)continue;
   auto gap=score(p,id[j],third).g.l-o.g.h;
   if(gap<=0)continue;
   if(!ready){O=score(b,org,true);ready=true;}
   auto N=score(b,id[j],third);
   I biggest=0;int who=-1;
   for(int i=0;i<7;i++){
     R d=i==6?N.t-O.t:N.d[i]-O.d[i];
     I fee=-(d*(b[i]-p[i])).l;gap-=fee;
     if(fee>biggest){biggest=fee;who=i;}
   }
   if(gap>0){centers++;return true;}
   if(gap>best){dim=who;best=gap;}
 }
 return false;
}

void visit(B b,int d=0){
 if(!trim(b))return;
 ++nodes;depth=max<I>(depth,d);
 if(nodes>16000000||d>55){
  printf("[FAIL] limit %lld depth %d",nodes,d);
  for(auto r:b)printf(" %.6f-%.6f",r.l/double(S),r.h/double(S));
  puts("");exit(1);
 }
 if(tests(b))return;
 int wt[]={5,6,7,4,5,2,3},k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visit(a,d+1);visit(b,d+1);
}
void panel(int j){
 check(j>=0&&j<32);
 nodes=depth=swaps=centers=sorts=0;
 I w=(28+j/8)*S/32,x=(8+j%8)*S/16;
 visit({R(x,x+S/16),R(S/2,S),R(w,w+S/32),R(S/16,S/2),R(S/2,S),R(0,S/2),R(0,S)});
 printf("[PASS] panel %d visits %lld depth %lld swap %lld center %lld sort %lld\n",j,nodes,depth,swaps,centers,sorts);fflush(stdout);
}
}
#ifndef Q2SIXHIGH_PROBE
int main(int argc,char**argv){
 if(argc==1||atoi(argv[1])==-1)for(int i=0;i<3;i++)guide::go(i);
 if(argc==1)for(int j=0;j<32;j++)mix2::panel(j);
 else for(int k=1;k<argc;k++)if(atoi(argv[k])!=-1)mix2::panel(atoi(argv[k]));
}
#endif
