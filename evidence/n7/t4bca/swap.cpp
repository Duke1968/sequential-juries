#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"
struct Better:Exchange{
 I check4(Box B,int m){
    R a=B[0],z=B[1];t=B[2]; Dlt=1-z; high=false;tail[2]=B[3];tail[3]=B[4];tail[4]=B[5];
    R X=sq(right(a)),lo=left(t),T=lo*X;
    R M=cap((1+3*X)/4,X+(1-X)*sq(1-T)/(sq(2-T)-T*lo));
    R V=lo*sq(left(a));
    R L=cap((1-V/2)/4,4*sq(1-V)*(1-V)/((sq(2-V)-V*lo)*(sq(2-V)-V*lo*sq(right(z)))));
    I ans=((1-M/z-(1+z)*L)/2).l;
    for(int i:{1,-1}){
       R u=bias(a,1,t,i),v=bias(a,z,t,i);
       R p=prob(a,1,t,i),q=prob(a,z,t,i);
       R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
       R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
       // Fourth confirmation forces copying on all remaining ballots.
       for(int j:{-1}){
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

I t4lower(const Cube &B,bool descending=false){
    auto [x,y,w,b,c,a,t]=B;
    R q=x/2;
    R p=prob(q,y,t,1);
    R A=bias(q,y,t,1),D=bias(q,y,t,-1);
    if(descending)std::swap(b,c);
    I av=Better{}.check4({A,w,t,b,c,a},2);
    I dv=Better{}.check4({D,w,t,b,c,a},0);
    return mixlo(p,av,dv);
}
bool compare(Cube &B,bool descending=false){return t4lower(B,descending)>0;}
I accepted=0;
void walk1(Cube b,int dep=0){
 auto &[x,y,w,f,c,a,t]=b;
 f.l=max(f.l,a.l); x.l=max(x.l,f.l);c.l=max(c.l,x.l);
 y.h=min(y.h,w.h); w.l=max(w.l,y.l);
 x.h=min(x.h,c.h); f.h=min(f.h,x.h);a.h=min(a.h,f.h);
 for(auto z:b)if(z.l>z.h)return;
 if(++visits>50000000||dep>=63){
   printf("[FAIL] visits%lld depth%d",visits,dep);for(auto z:b)printf(" %.6g:%.6g",double(z.l)/S,double(z.h)/S);puts("");exit(1);
 }
 
 if(compare(b)){++accepted;maxdepth=max<I>(maxdepth,dep);return;}
 int weights[]={2,4,6,8,7,1,4};int best=0;
 for(int i=1;i<7;i++) if(weights[i]*(b[i].h-b[i].l)>weights[best]*(b[best].h-b[best].l))best=i;
 I mid=(b[best].l+b[best].h)/2;check(mid>b[best].l);
 Cube g=b;
 b[best].h=g[best].l=mid;
 walk1(b,dep+1);walk1(g,dep+1);
}
#ifndef T4BCA_PROBE
int main(int argc,char**argv){
 int first=26,last=31;
 if(argc==2){
    char* end;
    long q=std::strtol(argv[1],&end,10);
    if(*end||q<first||q>last)return 2;
    first=last=int(q);
 }else if(argc!=1)return 2;
 for(int j=first;j<=last;j++){
   visits=maxdepth=accepted=0;
   R x(0,S/2),w(j*S/32,(j+1)*S/32),y(2*S/3,w.h),t(0,S);
   walk1({x,y,w,x,x,x,t});
   std::printf("[PASS] bca %d visits %lld accepted %lld depth %lld\n",j,visits,accepted,maxdepth);
   std::fflush(stdout);
 }
}
#endif
