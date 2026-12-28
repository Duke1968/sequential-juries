// Increasing tail with the runner-up fourth. See third.md.
#define TAIL12_INCREASING_FOURTH
#include "verify.cpp"
bool ordered4(Box b){
 using namespace direct;
 direct::A v;
 for(int i=0;i<6;i++)v[i]=direct::R(4*b[i].l,4*b[i].h);
 auto [x,y,w,c,d,t]=v;
 direct::I arr[]={y.h,direct::S,w.h,c.h,d.h};
 direct::I old=direct::up(x.h,4)+future(x.h/2,t.l,arr,5);
 direct::A ADO{x,y,w,1,d,c},DADO{d,y,w,1,x,c},src{x,y,1,w,c,d};
 direct::I f=lower(ADO,t,4);
 if(f>old)return true;
 old-=correction(direct::half(x),1,0,&src[1],t,false);
 return f>old||lower(ADO,t)>old||lower(DADO,t)>old||lower({d,x,w,1,y,c},t)>old;
}
void visit4(Box b,int dep=0){
 int idx[]={3,4,0,1,2};
 for(int i=1;i<5;i++)b[idx[i]].l=max(b[idx[i]].l,b[idx[i-1]].l);
 for(int i=3;i>=0;i--)b[idx[i]].h=min(b[idx[i]].h,b[idx[i+1]].h);
 for(R v:b)if(v.l>v.h)return;
 if(++total>90000000||dep>74){printf("[FAIL] calls%lld D%d",total,dep);for(auto v:b)printf(" %.8f:%.8f",double(v.l)/S,double(v.h)/S);puts("");exit(1);}
 maxdepth=max<I>(maxdepth,dep);
 if(test(b))return;
 if(ordered4(b)){reasons[3]++;return;}
 int W[]={3,4,6,3,4,1},k=0;
 for(int i=1;i<6;i++)if(W[i]*(b[i].h-b[i].l)>W[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Box c=b;c[k].h=b[k].l=mid;
 visit4(c,dep+1);visit4(b,dep+1);
}
int main(){
 R u(0,S),y(2*S/3,S),w(S/2,S);
 for(int j=0;j<4;j++){
    visit4({u,y,w,u,R(j*S/4,(j+1)*S/4),u});
    printf("[PASS] 346512 chart %d cumulative %lld depth %lld stats",j,total,maxdepth);
    for(auto v:reasons)printf(" %lld",v);puts("");fflush(stdout);
 }
}
