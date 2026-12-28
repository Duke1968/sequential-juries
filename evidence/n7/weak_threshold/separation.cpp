// Four unrestricted observations. Coordinates x/z,y/z,z^2,b/z.
#define N7_EARLY_TWO_HELPERS_ONLY
#include "../early_two/verify.cpp"
#include <algorithm>
#include <array>

namespace {
using Bounds=std::array<I,4>;
constexpr I extension=5*S/64;
I count=0,depth=0,accepted=0;

void cover(Bounds lo,Bounds hi,I d=0){
    hi[0]=min(hi[0],hi[1]);
    lo[1]=max(lo[0],lo[1]);
    if(lo[1]>hi[1])return;
    const I r=kminus(lo[0]/2,hi[1],hi[2],true);
    lo[3]=max(lo[3],kminus(r,S,lo[2],false));
    hi[3]=min(hi[3],max(kplus(r,S,lo[2],true)+extension,11*S/16));
    if(lo[3]>hi[3])return;

    check(++count<=20000000 && d<=57);
    depth=max(depth,d);
    I tail[]={hi[1],S,hi[3]};
    I high=up(hi[0],4)+future(hi[0]/2,lo[2],tail,3);
    I other[]={lo[0],lo[1],lo[3],S};
    std::sort(other,other+3);
    I low=other[0]/4+missing(up(other[0],2),hi[2],other+1,3);
    if(low>high){++accepted;return;}

    int k=0;
    const I weights[]={5,7,1,4};
    for(int i=1;i<4;i++)
        if(weights[i]*(hi[i]-lo[i])>weights[k]*(hi[k]-lo[k]))k=i;
    I mid=(hi[k]+lo[k])/2;
    check(lo[k]<mid && mid<hi[k]);
    auto left=hi;
    left[k]=mid;
    cover(lo,left,d+1);
    lo[k]=mid;
    cover(lo,hi,d+1);
}
}

int main(){
    cover({0,0,0,S/4},{S,S,S,3*S/4+extension});
    std::printf("[PASS] four-vote separation, %lld visits, %lld leaves, depth %lld\n",
                count,accepted,depth);
}
