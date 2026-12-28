#define N7_SMALL_CLOSE_HELPERS_ONLY
#include "../small_close/verify.cpp"
bool tiny=false;
void probe(Box lo,Box hi,int level=0){
 for(int j=1;j>=0;--j)lo[j]=max(lo[j],lo[j+1]);
 for(int j=1;j<=2;++j)hi[j]=min(hi[j],hi[j-1]);
 hi[4]=min(hi[4],up(S*S,sq(lo[3])));
 for(int j=0;j<5;++j)if(lo[j]>hi[j])return;
 auto [h,r,l,c,s]=lo;
 auto [H,R,L,C,t]=hi;
 I lb=basis(r,h,t)+extra(r,R,h,H,l,c,C,s,t);
 I x=min(S/2,L);
 I ub=tiny?upper3(L,R,S,s,c,C,H,L,L):upper3(x,x,S,s,c,C,H,R,L);
 if(lb>ub){++leaves;depth=max<I>(depth,level);return;}
 if(level>55||leaves>500000){
    printf("[FAIL] enclosure %lld %lld %lld %lld %lld slack %lld leaves %lld\n",h,r,l,c,s,lb-ub,leaves);exit(1);
 }
 I w[5]={6,6,4,5,4};int j=0;
 for(int i=1;i<5;i++)if(w[i]*(hi[i]-lo[i])>w[j]*(hi[j]-lo[j]))j=i;
 I mid=(hi[j]+lo[j])/2;
 check(mid>lo[j]&&mid<hi[j]);
 Box a=hi,b=lo; a[j]=b[j]=mid;
 probe(lo,a,level+1);probe(b,hi,level+1);
}
int main(){
 probe({15*S/16,15*S/16,0,13*S/8,0},{S,S,S,7*S/4,up(64*S,169)});
 std::printf("[PASS] large sixth ability %lld boxes depth %lld\n",leaves,depth);
 tiny=true;leaves=depth=0;
 probe({49*S/50,15*S/32,0,13*S/8,0},{S,17*S/32,up(3*S,20),7*S/4,up(64*S,169)});
 std::printf("[PASS] small sixth ability %lld boxes depth %lld\n",leaves,depth);
}
