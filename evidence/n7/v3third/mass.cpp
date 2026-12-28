#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main q4thirda_main
#include "../q4thirda/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

namespace v3third {
// Reuse the conditional credits, path enclosure valid() and trailer()
// from q4thirda. Here the opener exceeds half.
void mass(Group p,bool ordered,int depth=0){
 auto &[x,y,w,t,l]=p;
 if(ordered){
   y.h=min(y.h,w.h);
   w.l=max(w.l,y.l);
 }
 x.h=min(x.h,y.h);
 y.l=max(y.l,x.l);
 if(x.l>x.h||y.l>y.h||w.l>w.h)return;
 if(!ordered){
   R u=K(K(x/2,y,t),1,t);
   w.l=max(w.l,u.l+S/16);
   if(w.l>w.h)return;
 }
 if(++nodes>5000000||depth>=74){puts("[FAIL] mass guard");exit(1);}
 deep=max<I>(deep,depth);
 if(valid(p)){++leaves;return;}
 const int wt[]={3,3,7,1,4};
 int i=0;
 for(int j=1;j<5;j++)if(wt[j]*(p[j].h-p[j].l)>wt[i]*(p[i].h-p[i].l))i=j;
 Group q=p;I mid=(p[i].l+p[i].h)/2;check(mid>p[i].l);
 p[i].h=mid;q[i].l=mid;
 mass(p,ordered,depth+1);mass(q,ordered,depth+1);
}

// Extend the trailer credit to h>=1/32 with no cap beyond t<=1/4.
// The earlier theorem already covers h>=3/16.
void extra(Box p,int depth=0){
 p[1].h=min(p[1].h,p[2].h);
 p[2].l=max(p[2].l,p[1].l);
 p[2].h=min(p[2].h,up(7*p[1].h+8*S,15));
 for(auto a:p)if(a.l>a.h)return;
 if(++nodes>5000000||depth>=65){puts("[FAIL] trailer guard");exit(1);}
 deep=max<I>(deep,depth);
 if(trailer(p)){++leaves;return;}
 const int wt[]={4,3,2,6};
 int i=0;
 for(int j=1;j<4;j++)if(wt[j]*(p[j].h-p[j].l)>wt[i]*(p[i].h-p[i].l))i=j;
 Box q=p;I mid=(p[i].l+p[i].h)/2;check(mid>p[i].l);
 p[i].h=mid;q[i].l=mid;
 extra(p,depth+1);extra(q,depth+1);
}
}

int main(){
 using namespace v3third;
 R x(S/2,S),w(7*S/8,S),T(0,S);
 for(bool ordered:{false,true}){
   nodes=deep=leaves=0;
   for(int i=4;i<32;i++)mass({x,x,w,T,R(i*S/32,(i+1)*S/32)},ordered);
   printf("[PASS] mass %d visits %lld accepted %lld depth %lld\n",int(ordered),nodes,leaves,deep);
 }
 nodes=deep=leaves=0;
 for(int i=1;i<6;i++)for(int j=0;j<4;j++)for(int k=j;k<4;k++)
    extra({R(i*S/32,(i+1)*S/32),R(j*S/4,(j+1)*S/4),R(k*S/4,(k+1)*S/4),R(0,S/4)});
 printf("[PASS] trailer visits %lld accepted %lld depth %lld\n",nodes,leaves,deep);
}
