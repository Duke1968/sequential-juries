#define OPENING_TESTS
#include "../seven_first/high.cpp"
#include <ctime>
struct Exchange:Weighted{
 // Conditional continuation after four and five votes, with magnitude slopes.
 struct Val {R y,s;};
 Val suffix(R v,int m,int k){
   R h=tail[k];
   if(k==4)return {gain(v,h),0-slp(v,v,h)};
   if(abs(m)+2+k>=8)return {0,0};
   Val cp{0,0};
   bool copy=v.h>=h.l;
   if(copy&&k==2&&m!=2)cp=suffix(big(v,h),m+1,3);
   if(v.l>=h.h)return cp;
   R a=cap(v,h);
   Val b{gain(a,h),0-slp(a,a,h)};
   for(int i:{1,-1}){
      int j=1+i*m;
      if(abs(j)+2+(k+1)>=8)continue;
      R u=bias(a,h,t,i),p=prob(a,h,t,i);
      R dv=i*(1-t*u*(h-2*i*a))/D(i*a,h,t);
      R dp=i*(2+t*(sq(h)-3*sq(a)))/(4*h);
      Val next=suffix(u,j,k+1);
      b.y=b.y+p*next.y;
      b.s=b.s+dp*next.y+p*dv*next.s;
   }
   return copy?Val{hull(cp.y,b.y),hull(cp.s,b.s)}:b;
 }
 I check4(Box B,int m){
    R a=B[0],z=B[1];t=B[2]; Dlt=1-z; high=false;tail[2]=B[3];tail[3]=B[4];tail[4]=B[5];
    R X=sq(right(a)),T=t*X;
    R M=cap((1+3*X)/4,X+(1-X)*sq(1-T)/(sq(2-T)-T*t));
    R V=t*sq(a);
    R L=cap((1-V/2)/4,4*sq(1-V)*(1-V)/((sq(2-V)-V*t)*(sq(2-V)-V*t*sq(z))));
    I ans=((1-M/z-(1+z)*L)/2).l;
    for(int i:{1,-1}){
       R u=bias(a,1,t,i),v=bias(a,z,t,i);
       R p=prob(a,1,t,i),q=prob(a,z,t,i);
       R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
       R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
       for(int j:{1,-1}){
         int margin=1+j*(1+i*m);
         if(margin==4)continue;
         R r=bias(u,z,t,j),s=bias(v,1,t,j);
         R pa=prob(u,z,t,j),pb=prob(v,1,t,j);
         R E=j*mean(u,v),A=mean(r,s),C=mean(z,1);
         R dr=(1-A*t*E+j*(1-A*t*(C-2*E))*du)/mean(D(j*u,z,t),D(j*v,1,t));
         R dpa=j*((t*C+(2-t*(sq(u)+u*v+sq(v)))*C/z)*du+t*mean(u,v)-mean(u*(2-t*sq(u)),v*(2-t*sq(v)))/z)/4;
         R dm=meet(dp*pa+q*dpa,dp*pb+p*dpa);
         if(Dlt.l>0){dr=meet(dr,(s-r)/Dlt);dm=meet(dm,(q*pb-p*pa)/Dlt);}

         R ja=p*sq(D(j*u,z,t))/(4*z),jb=q*sq(D(j*v,1,t))/4;
         I term=go({r,s,dr},{p*pa,q*pb,dm},2,margin,ja,jb);
         R c=tail[2],d=tail[3],v=hull(r,s);
         if(c.l>=S/128&&d.l>=S/128&&c.l<=v.h&&c.h>=v.l){
            Val h=suffix(v,margin,2);
            term=max(term,(dm*h.y+mean(p*pa,q*pb)*dr*h.s).l);
         }
         ans+=term;
       }
    }
    return ans;
 }
};
I visits,maxdepth;
void walk(Box b,int m,int dep=0){
 auto &c=b[3],&d=b[4],&e=b[5];
 d.l=max(d.l,e.l);e.h=min({e.h,d.h,up(7*c.h+8*d.h,15)});
 if(c.l>c.h||d.l>d.h||e.l>e.h)return;
 if(++visits>40000000||dep>70){
    printf("[FAIL] visits%lld depth%d",visits,dep);
    for(auto x:b)printf(" %.6g:%.6g",double(x.l)/S,double(x.h)/S);puts("");exit(1);
 }
 maxdepth=max<I>(maxdepth,dep);
 if(Exchange{}.check4(b,m)>0)return;
 int w[]={5,6,1,3,3,2},k=0;
 for(int i=1;i<6;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Box g=b;g[k].h=b[k].l=mid;walk(g,m,dep+1);walk(b,m,dep+1);
}
#ifndef N7_TWOHIGH_PROBE
int main(){
 const I caps[]={S/4,21*S/64,3*S/8};
 R h(0,S/2);
 for(int j=0;j<3;j++){
   visits=maxdepth=0;
   walk({R(0,caps[j]),R(j<2?2*S/3:11*S/16,S),R(0,S),h,h,h},j?2:0);
   printf("[PASS] third exchange %d visits%lld depth%lld cpu%.1f\n",j,visits,maxdepth,double(clock())/CLOCKS_PER_SEC);
   fflush(stdout);
 }
 return 0;
}
#endif
