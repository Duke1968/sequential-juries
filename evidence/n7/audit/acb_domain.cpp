// New bounds and traversal accounting. Reuse the frozen pointwise winner test.
#define V3ACB_PROBE
#include "n7/v3third/acb.cpp"
#include <array>
#include <cstdio>
#include <cstdlib>
namespace secondary {
using Z = long long;
using W = __int128;
constexpr Z F=Z(1)<<39, ratio=F/S;
static_assert(S==(1LL<<26) && ratio*S==F);
struct Cell{ Z l,h; };
using Box=std::array<Cell,7>;
void require(bool b,const char* reason){
    if(!b){std::fprintf(stderr,"[FAIL] %s\n",reason);std::exit(2);}
}
Z quotient(W a,W b,bool round_up){
    require(a>=0&&b>0,"fraction domain");
    return Z((a+(round_up?b-1:0))/b);
}
// Bounds from a single directed rounding of the denominator correction.
Z post(Z v,Z h,Z t,int sign,bool high){
    if(sign<0&&v>=h)return 0;
    require(0<=v&&v<=h&&h<=F&&0<=t&&t<=F,"posterior domain");
    W term=W(t)*v*(h-sign*v);
    Z D=2*F+sign*quotient(term,W(F)*F,(sign<0)==high);
    return quotient(W(h+sign*v)*F,D,high);
}
bool valid(const Box& p){for(auto c:p)if(c.h<c.l)return false;return true;}
int independent(Box& p,int mode){
    // Intersect the chains via prefix maximum and suffix minimum.
    int i=mode==0?2:0, j=mode==0?0:mode==1?2:1, k=mode==2?2:1;
    if(3*p[k].h<=2*F)return 1;
    p[k].l=std::max(p[k].l,2*F/3);
    p[j].l=std::max(p[j].l,p[i].l);
    p[k].l=std::max(p[k].l,p[j].l);
    p[j].h=std::min(p[j].h,p[k].h);
    p[i].h=std::min(p[i].h,p[j].h);
    if(!valid(p))return 2;
    auto &[x,y,w,a,c,e,t]=p;
    if(w.l>=7*F/8){
        if(mode==2)return 3;
        Z v=post(x.h/2,y.h,t.l,+1,true);
        if(post(v,F,t.l,+1,true)+F/16<=w.l)return 4;
    }
    Z ml=post(x.h/2,y.l,t.l,-1,false);
    Z mh=post(x.l/2,y.h,t.h,-1,true);
    Z sl=post(ml,F,t.h,+1,false),sh=post(mh,F,t.l,+1,true);
    if(sl>=w.h){
        Z dh=post(ml,F,t.h,-1,true);
        a.l=std::max(a.l,post(dh,w.l,t.l,-1,false));
    }else if(w.l>=sh)a.l=std::max(a.l,post(sh,w.l,t.l,-1,false));
    a.h=std::min({a.h,e.h,c.h});
    e.h=std::min({e.h,c.h,quotient(7*a.h+8*c.h,15,true)});
    e.l=std::max(e.l,a.l);
    c.l=std::max(c.l,e.l);
    return valid(p)?0:5;
}
struct Accounting {
    Z entered=0,live=0,closed=0,height=0,reason[6]={};
    void inspect(B b,int d){
        ++entered;
        Box p;
        for(int n=0;n<7;++n)p[n]={ratio*b[n].l,ratio*b[n].h};
        int skip=independent(p,lab::mode);
        if(!lab::trim(b)){
            require(skip>0,"unjustified discard");
            ++reason[skip];return;
        }
        if(!skip)for(int n=0;n<7;++n){
            require(p[n].l>=ratio*b[n].l&&p[n].h<=ratio*b[n].h,"lost subdomain");
        }
        ++live;
        require(live<=6000000&&d<=58,"guard");
        height=std::max(height,Z(d));
        if(d>=9&&lab::test(b)){++closed;return;}
        const int weights[]={4,4,5,6,5,4,2};
        int axis=0;
        auto width=[&](int n){return weights[n]*(b[n].h-b[n].l);};
        for(int n=1;n<7;++n)if(width(n)>width(axis))axis=n;
        if(d>=9&&lab::dim>=0)axis=lab::dim;
        auto l=b[axis].l,h=b[axis].h,mid=l+(h-l)/2;
        require(l<mid&&mid<h,"stall");
        auto right=b;
        b[axis].h=right[axis].l=mid;
        inspect(b,d+1);inspect(right,d+1);
    }
};
}
int main(){
    using namespace secondary;
    for(int i=0;i<3;++i)for(int j=8;j<=15;++j){
        lab::mode=i;lab::dom=lab::project=0;
        Accounting r;
        R big(S/2,S),small(0,S/2);
        r.inspect({big,big,R(j*S/16,(j+1)*S/16),small,small,small,R(0,S)},0);
        require(r.entered==2*(r.live-r.closed)+1,"tree size");
        std::printf("%d %d %lld %lld %lld %lld %lld",i,j,r.live,r.height,r.closed,lab::dom,lab::project);
        for(int z=1;z<=5;++z)std::printf(" %lld",r.reason[z]);
        std::puts("");std::fflush(stdout);
    }
}
