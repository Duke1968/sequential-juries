#define V3ACB_PROBE
#include "../v3third/acb.cpp"
namespace bsmall {
// Positions in each box: x,y,w,b,c,a,t. Here b is middle weak.
using lab::Id;
using uw::G;
int mode,dim;
bool trim(B&b){
 auto& [x,y,w,f,c,a,t]=b;
 auto sort=[](R &l,R &h){l.h=min(l.h,h.h);h.l=max(h.l,l.l);};
 for(int rep:{0,1}){
   if(mode==0){sort(w,x);sort(x,y);}
   else{sort(x,w);sort(w,y);}
   y.l=max(y.l,2*S/3);
   for(auto r:b)if(r.l>r.h)return false;
 }
 R m=km(half(x),y,t),u=plusK(m,1,t),v=km(m,1,t);
 if(u.l>=w.h)f.l=max(f.l,km(v,w,t).l);
 else if(w.l>=u.h)f.l=max(f.l,km(u,w,t).l);
 sort(a,f);sort(f,c);sort(a,f);
 for(auto r:b)if(r.l>r.h)return false;
 return true;
}
bool test(B b){
 dim=-1;
 bool small=b[3].l<S/32,clamp=small&&b[4].l<S/32;
 check(!small||b[3].h<=S/32);
 B p=b;
 for(auto &u:p)u=pt((u.l+u.h)/2);
 B a=b,r=p,l=b,U=p;
 if(small)a[3]=r[3]=0;
 if(clamp){a[4]=r[4]=pt(max(b[4].h,S/32));}
 if(small)l[5]=l[3]=U[5]=U[3]=0;
 G o=lab::old(r),O;bool ready=false;
 int i=mode==0?2:0,j=mode==0?0:2,k=1;
 I best=-(1LL<<50);
 for(Id id:{Id{i,j,k,4,3,5},Id{4,j,k,i,3,5},Id{4,i,k,j,3,5}}){
   G z=lab::rival(U,id);I s=z.g.l-o.g.h;
   if(small)s-=up(35*mulup(b[3].h,b[3].h),64);
   if(s<=0)continue;
   if(!ready){O=lab::old(a);ready=true;}
   G F=lab::rival(l,id);
   B lo={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t},hi;
   hi[id[0]]=F.d[0];hi[id[1]]=F.d[1];hi[id[2]]=F.d[2];
   hi[id[3]]=F.d[4];hi[3]=F.d[5];hi[5]=F.de;hi[6]=F.t;
   if(small)lo[3]=hi[3]=hi[5]=0;
   if(clamp)lo[4]=0;
   I loss=0;int who=-1;
   for(int k=0;k<7;k++){
      I fee=-((hi[k]-lo[k])*(b[k]-p[k])).l;
      s-=fee;if(fee>loss){loss=fee;who=k;}
   }
   if(s>0)return true;
   if(s>best){best=s;dim=who;}
 }
 return false;
}
long long boxes,accepted,deep8;
void visit(B b,int dep=0){
 if(!trim(b))return;
 if(++boxes>5000000||dep>58){
   printf("[FAIL] visits %lld depth %d",boxes,dep);
   for(auto v:b)printf(" %.7g..%.7g",double(v.l)/S,double(v.h)/S);
   puts("");exit(1);
 }
 deep8=max(deep8,I(dep));
 if(dep>4&&test(b)){++accepted;return;}
 const int wt[]={4,4,5,6,5,4,2};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dep>4&&dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visit(a,dep+1);visit(b,dep+1);
}
void panel(int m,bool high){
 mode=m;
 R hi(S/2,S),lo(S/32,S/2),small(0,S/32),u(0,S);
 R f=high?R(S/32,S/16):small;
 boxes=accepted=deep8=0;
 for(int j=8;j<16;j++){
   R w(j*S/16,(j+1)*S/16);
   visit({hi,hi,w,f,lo,R(0,f.h),u});
   if(!high)visit({hi,hi,w,f,small,small,u});
 }
 printf("[PASS] mode %d high %d visits %lld accepted %lld depth %lld\n",m,int(high),boxes,accepted,deep8);fflush(stdout);
}
}
#ifndef V3BSMALL_PROBE
int main(){
 for(bool h:{false,true})for(int m:{0,1})bsmall::panel(m,h);
}
#endif
