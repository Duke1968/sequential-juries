#define U7YX_PROBE
#include "../u7yx/verify.cpp"
namespace qq{
using ex::Tree;using uw::G;using ex::Ind;
R extra(const B &s,R t,R v,int k,int m){
 if(abs(m)+k>=8)return 0;
 R h=s[k];
 if(k==6)return gain(h,v);
 if(v.l>=h.h)return extra(s,t,v,k+1,m+1);
 R a=extra(s,t,plusK(v,h,t),k+1,m+1);
 R b=extra(s,t,km(v,h,t),k+1,1-m);
 return gain(h,v)+mix(prob(v,h,t),a,b);
}
int dim,mode;
R midpoint(const B &p,Ind id){
 B s={p[id[0]],p[id[1]],p[id[2]],1,p[id[4]],p[id[5]],p[6]};
 return s[0]+extra(s,p[3],half(s[0]),1,1);
}
bool test(B b){
 B p=b;
 for(auto&v:p)v=pt((v.l+v.h)/2);
 std::array<int,5> rank{0,1,2,4,5};
 std::sort(rank.begin(),rank.end(),[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 auto [a,h,c,d,e]=rank;
 Ind ids[]={{c,d,e,3,h,a},{h,d,e,3,c,a},{h,c,e,3,d,a},{c,d,e,3,a,h}};

 R old=midpoint(p,{0,1,2,3,4,5});
 I s=0;Ind chosen=ids[0];
 for(Ind id:ids){
   I gap=midpoint(p,id).l-old.h;
   if(gap>s){s=gap;chosen=id;}
 }
 if(s<=0)return false;
 A ab={b[0],b[1],b[2],1,b[4],b[5]};
 auto O=Tree{ab,b[3],b[6]}.go();
 auto F=Tree{ex::place(ab,chosen),b[3],b[6]}.go();
 B lo={O.d[0],O.d[1],O.d[2],O.t,O.d[4],O.d[5],O.de},hi;
 for(int k:{0,1,2,4,5})hi[chosen[k]]=F.d[k];
 hi[6]=F.de;hi[3]=F.t;
 I loss=0;
 for(int k=0;k<7;k++){
   I fee=-((hi[k]-lo[k])*(b[k]-p[k])).l;
   s-=fee;
   if(fee>loss&&b[k].h-b[k].l>1){loss=fee;dim=k;}
 }
 return s>0;
}
bool trim(B& b){
 auto &[x,y,z,t,c,d,e]=b;
 y.h=min(y.h,x.h);x.l=max(x.l,y.l);
 if(mode){c.h=min(c.h,d.h);d.l=max(c.l,d.l);}
 else{d.h=min(c.h,d.h);c.l=max(c.l,d.l);}
 for(auto v:b)if(v.h<v.l)return false;
 return true;
}
I nodes,maxdepth,fc,cc;
void walk(B b,int dep=0){
 if(!trim(b))return;
 if(++nodes>20000000||dep>58){
    printf("[FAIL] dep %d",dep);
    for(R x:b)printf(" %.7f:%.7f",double(x.l)/S,double(x.h)/S);
    puts("");exit(1);
 }
 maxdepth=max<I>(maxdepth,dep);
 dim=-1;
 if(dep>=5&&test(b)){++cc;return;}
 if(dep>=12&&ex::flip(b)){++fc;return;}
 const int weights[]={7,8,6,3,7,7,1};
 int k=0;
 for(int i=1;i<7;i++)if(weights[i]*(b[i].h-b[i].l)>weights[k]*(b[k].h-b[k].l))k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B a=b;a[k].h=b[k].l=mid;
 walk(a,dep+1);walk(b,dep+1);
}
void panel(int m,int j){
 mode=m;
 R h(S/2,S),l(0,S/2),t(0,S),x(j*S/8,(j+1)*S/8);
 nodes=maxdepth=cc=fc=0;
 walk({x,h,h,t,h,h,l});
 printf("[PASS] q1open m%d j%d visits %lld max %lld center %lld reversal %lld\n",mode,j,nodes,maxdepth,cc,fc);
 fflush(stdout);
}
}
#ifndef Q1OPEN_PROBE
int main(int argc,char**argv){
 if(argc==1){for(int m:{1,0})for(int j:{4,5,6,7})qq::panel(m,j);}
 else{
   check(argc==3);int m=atoi(argv[1]),j=atoi(argv[2]);
   check(0<=m&&m<=1&&4<=j&&j<=7);qq::panel(m,j);
 }
}
#endif
