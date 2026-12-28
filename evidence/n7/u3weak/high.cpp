#define U3WEAK_PROBE
#include "verify.cpp"
namespace trio {
using uw::Engine;using uw::lead;using uw::mag;using uw::slope;
using Arr=std::array<R,7>;
I cnt,dirs,cent,close,maxdep;
bool bca,inc;
int role;
// lead() differentiates by voter. Use the same permutation as that helper.
using uw::perm;
void init(int mode){
 bca=mode&1;inc=mode&2;role=mode>>2;
 perm[0]=bca?4:5;perm[1]=9-perm[0];perm[2]=2;
 if(role==1)std::swap(perm[1],perm[2]);
 if(role==2){std::swap(perm[1],perm[2]);std::swap(perm[0],perm[1]);}
 perm[3]=3;perm[4]=int(inc);perm[5]=int(!inc);
}
bool trim(Arr &o){
 auto &[x,y,z,t,h,d,e]=o;
 for(int rep=0;rep<2;rep++){
   x.h=min(x.h,2*y.h);y.l=max(y.l,x.l/2);
   d.l=max(d.l,e.l);e.h=min(e.h,d.h);
   auto sort=[](R &a,R &b){b.l=max(b.l,a.l);a.h=min(a.h,b.h);};
   sort(o[perm[5]],o[perm[4]]);
   o[perm[2]].l=max(o[perm[2]].l,8*S/13);
   sort(o[perm[0]],o[perm[1]]);sort(o[perm[1]],o[perm[2]]);
 }
 for(R a:o)if(a.l>a.h)return false;
 return true;
}
A reord(A a){
 A b;for(int i=0;i<6;i++)b[i]=a[perm[i]];return b;
}
bool direct(A a,A b,R e,R t){
 auto [x,y,z,m,h,d]=a;
 I u[]={y.h,z.h,S,h.h,d.h,e.h};
 R seq[]={y,z,1,bca?h:pt(h.h),pt(d.h),pt(e.h)};
 I upper=up(x.h,4)+future(x.h/2,t.l,u,6);
 b[5]=b[4];b[4]=e;
 I val=lower(b,t,4);
 if(val>upper)return true;
 upper-=loss(half(x),1,0,seq,t);
 return val>upper||lower(b,t)>upper;
}
int dim;
bool center(A a,A b,R e,R t,bool include){
 check(include); // The high suffix comparison uses all seven voters.
 A q;
 for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 if(q[0].l>2*q[1].l)q[1]=pt(up(q[0].l,2));
 R T=pt((t.l+t.h)/2),E=pt((e.l+e.h)/2);
 A r=reord(q);
 auto base=lead(q,r,T);
 R LO=r[5],V=b[5];r[5]=r[4];r[4]=E;b[5]=b[4];b[4]=e;
 R p=Engine{q,T,include?E:pt(e.h)}.go().g,v=Engine{r,T,include?LO:0}.go().g;
 I gap=(base.val+v-p).l;
 if(gap<=0)return false;
 auto l=lead(a,reord(a),t);
 auto old=Engine{a,t,include?e:pt(e.h)}.go(),fresh=Engine{b,t,include?V:0}.go();
 A grad=l.g;
 for(int i=0;i<6;i++){
   int j=perm[i];R der=i==4?fresh.d[5]:(i==5?fresh.de:fresh.d[i]);grad[j]=grad[j]+der-old.d[j];
 }
 a[3]=t;q[3]=T;
 I worst=0;int k=-1;
 auto test=[&](int i,R g,R a,R b){I cost=-(g*(a-b)).l;gap-=cost;if(cost>worst&&a.h-a.l>1){k=i;worst=cost;}};
 for(int j=0;j<6;j++)test(j,grad[j],a[j],q[j]);
 if(include)test(6,fresh.d[4]-old.de,e,E);
 if(k>=0)dim=k;
 return gap>0;
}
void visit(Arr p,int dep=0){
 if(!trim(p))return;
 auto [x,y,z,t,h,d,e]=p;
 if(++cnt>4000000||dep>=66){printf("[FAIL] %lld depth%d",cnt,dep);for(auto a:p)printf(" %.4f-%.4f",double(a.l)/S,double(a.h)/S);puts("");exit(1);}
 maxdep=max(maxdep,I(dep));
 if(min(x.l,y.l)>=31*S/64&&max(h.h,d.h)<=33*S/64){close++;return;}
 A a{x,y,z,1,h,d},b=reord(a);
 if(direct(a,b,e,t)){dirs++;return;}
 dim=-1;
 if(y.l>=S/16){


   if(center(a,b,e,t,true)){cent++;return;}
   if(dep<8)dim=-1;
 }
 int k=dim;
 if(k<0){
   const int wt[]={5,6,6,2,6,6,1};
   k=0;for(int j=1;j<7;j++)if(wt[j]*(p[j].h-p[j].l)>wt[k]*(p[k].h-p[k].l))k=j;
 }
 I mid=(p[k].l+p[k].h)/2;check(mid>p[k].l);
 Arr b0=p;p[k].h=b0[k].l=mid;visit(p,dep+1);visit(b0,dep+1);
}
}
namespace trio {
bool face(A a,R t,R e){
 auto g=Engine{a,t,e}.go();auto [x,y,z,m,h,d]=a;
 R xq=half(x);
 R fx=g.d[0]+mag(z,t)*slope(xq*xq,y,t)*xq;
 R fy=g.d[1]+mag(z,t)*(1-t*xq*xq)*y/2;
 auto fz=g.d[4],fd=g.d[5];
 R fe=g.de;
 return min(fx.l,fy.l)>fe.h&&fx.l+fy.l>fd.h+fe.h&&fy.l>max(fz.h,fd.h)
   &&fx.l+fy.l>fz.h+fd.h&&fy.l+fz.l>fd.h+fe.h;
}
I tubecount;
using Args=std::array<R,7>;
void step(Args p,int dep=0){
 if(++tubecount>500000||dep>45){printf("[FAIL] %lld %d",tubecount,dep);for(auto a:p)printf(" %.3f-%.3f",double(a.l)/S,double(a.h)/S);puts("");exit(1);}
 auto [x,y,z,h,d,e,t]=p;
 if(face({x,y,z,1,h,d},t,e))return;
 int wt[]={6,8,5,10,8,2,2},j=0;
 for(int i=1;i<7;i++)if(wt[i]*(p[i].h-p[i].l)>wt[j]*(p[j].h-p[j].l))j=i;
 I mid=(p[j].h+p[j].l)/2;Args b=p;p[j].h=b[j].l=mid;
 step(p,dep+1);step(b,dep+1);
}
void tube(){
 R w(31*S/64,33*S/64);
 step({w,w,R(8*S/13,S),w,w,w,R(0,S)});
 printf("[PASS] common derivative comparison %lld visits\n",tubecount);
 fflush(stdout);
}
void panel(int mode,int k){
 cnt=dirs=cent=close=maxdep=0;
 init(mode);
 R w(0,S/2),h(S/2,S),unit(0,S);
 Arr p{w,w,h,unit,h,h,h};p[perm[2]]=R(k*S/8,(k+1)*S/8);
 visit(p);
 printf("[PASS] mode=%d slab=%d visits=%lld direct=%lld center=%lld face=%lld depth=%lld\n",mode,k,cnt,dirs,cent,close,maxdep);
 fflush(stdout);
}
}
#ifndef U3HIGH_PROBE
int main(int argc,char**argv){
 if(argc==2&&atoi(argv[1])==-1){trio::tube();return 0;}
 if(argc==1)trio::tube();
 int lo=0,hi=11,first=4,last=7;
 if(argc>=2)lo=hi=atoi(argv[1]);
 if(argc>=3)first=last=atoi(argv[2]);
 check(argc<=3&&lo>=0&&hi<=11&&first>=4&&last<=7);
 for(int mode=lo;mode<=hi;mode++)for(int k=first;k<=last;k++)trio::panel(mode,k);
}
#endif
