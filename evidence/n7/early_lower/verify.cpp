#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main oldmain
#include "../early_two/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
I omitted(const Box &a,const Box& b,int idx,I opener,I v,const I *L,const I *T,int n){
    I C=a[3],E=b[3],s=a[4],t=b[4],x=opener/2;
    auto rec=[&](auto self,I l,I h,I weight,int positive,int negative)->I{
      if(!weight)return 0;
      int z=7-positive-negative;
      if(positive==4||negative==4) return mul(weight,missing(h,s,T+n-z,z));
      if(z==1)return 0;
      I e=L[n-z],f=T[n-z];
      I win=mul(weight,p(l,f,s,false));
      I l1=l<e?kplus(l,e,t,false):l,h1=h<f?kplus(h,f,s,true):h;
      I total=self(self,l1,h1,win,positive+1,negative);
      if(h<e){
        I upset=mul(weight,S-p(h,e,t,true));
        total+=self(self,kminus(h,e,s,false),kminus(l,f,t,true),upset,negative+1,positive);
      }
      return total;
    };
    if(!idx)return rec(rec,C/2,up(E,2),4*C,1,0);
    I plus=mul(C+x,2*S+mul(s,mul(x,C-v)));
    I minus=mul(C-v,2*S-mulup(t,mulup(v,E+v)));
    return rec(rec,kplus(x,C,t,false),kplus(v,E,s,true),plus,2,0)+
           rec(rec,kminus(v,C,s,false),kminus(x,E,t,true),minus,1,1);
}
bool tight(Box a,Box b,int idx){
    I y=b[0],x=b[1],s=b[2],C=a[3],t=a[4];
    I T[6]={S,y,x,s,b[5],b[6]};
    I L[6]={S,a[0],a[1],a[2],a[5],a[6]};
    int n=idx?5:6;
    I v=idx?up(T[idx-1],2):0,opener=idx?L[idx-1]:0;
    if(idx)for(int j=idx-1;j<5;j++){T[j]=T[j+1];L[j]=L[j+1];}
    I k=kminus(v,C,t,false),h=kplus(v,C,t,false);
    if(k>=T[0])return true;
    I target=base(a[1],a[0],b[4])+extra(a,b)-up(v*v,S);
    I W=mulup(C-v,2*S-mul(t,mul(v,C+v)));
    if(k<S/2)W=min(up(W*S,4*mul(k,S-k)),mulup(b[3]-v,2*S-mul(t,mul(v,C+v))));
    I V=mulup(C+v,2*S+mulup(t,mulup(v,C-v)));
    for(int j=0;j<n;j++){
        I z[6];for(int i=0;i<n;i++)z[i]=min(i,j);
        bool ok=true;
        do{
            I tail[6];for(int i=0;i<n;i++)tail[i]=T[z[i]];
            I G=future(k,t,tail,n),R=h==k?G:future(h,t,tail,n);
            if(W*G+V*R>=S*target){
                I low[6];for(int i=0;i<n;i++)low[i]=L[z[i]==j?n-1:z[i]];
                if(W*G+V*R>=S*(target+omitted(a,b,idx,opener,v,low,tail,n))){ok=false;break;}
            }
        }while(std::next_permutation(z,z+n));
        if(ok)return true;
    }
    return false;
}

void refine(Box a,Box b,int idx,int depth=0){
    for(int j=1;j<3;j++)b[j]=min(b[j],b[j-1]);
    b[5]=min(b[5],b[2]);b[6]=min(b[6],b[5]);
    a[5]=max(a[5],a[6]);a[2]=max(a[2],a[5]);
    for(int j=1;j>=0;j--)a[j]=max(a[j],a[j+1]);
    b[4]=min(b[4],up(S*S,mul(a[3],a[3])));
    for(int j=0;j<7;j++)if(a[j]>b[j])return;
    ++nodes;
    if(tight(a,b,idx)){++leaves;deep=max<I>(deep,depth);return;}
    if(depth>=140||nodes>30000000){
        std::printf("[FAIL] idx%d depth %d n%lld",idx,depth,nodes);
        for(auto q:a)std::printf(" %.6g",double(q)/S);
        std::puts("");std::exit(1);
    }
    I wt[7]={8,6,5,7,6,3,2};
    I best=0;int j=0;
    for(int i=0;i<7;i++)if((b[i]-a[i])*wt[i]>best){j=i;best=(b[i]-a[i])*wt[i];}
    I mid=(a[j]+b[j])/2;check(mid>a[j]);
    Box left=b,right=a;left[j]=right[j]=mid;
    refine(a,left,idx,depth+1);refine(right,b,idx,depth+1);
}
#ifndef N7_EARLY_LOWER_HELPERS_ONLY
int main(){
    I total=0;
    for(int idx=6;idx>=0;idx--){
        nodes=leaves=deep=0;
        refine({0,0,0,5*S/4,0,0,0},{S,S,S,up(4*S,3),up(16*S,25),S,S},idx);
        std::printf("[PASS] early-lower idx%d %lld leaves depth %lld\n",idx,leaves,deep);std::fflush(stdout);
        total+=leaves;
    }
    std::printf("[PASS] C=5/4 to 4/3 total %lld leaves\n",total);
}
#endif

