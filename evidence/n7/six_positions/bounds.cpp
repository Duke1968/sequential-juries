#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using std::min;
using std::max;
#define N7_EARLY_TWO_HELPERS_ONLY
#include "../early_two/verify.cpp"
I floorq(I x,I y){check(y>0);return x<0?-((-x+y-1)/y):x/y;}
I ceilq(I x,I y){return -floorq(-x,y);}
struct R{
    I l,h;
    R(int n=0):l(S*n),h(l){}
    R(I a,I b):l(a),h(b){check(l<=h);}
};
R half(R x){return {floorq(x.l,2),ceilq(x.h,2)};}
R km(R v,R h,R t){
    return {kminus(v.h,h.l,t.l,false),kminus(v.l,h.h,t.h,true)};
}
R prob(R v,R h,R t){
    return {p(v.l,h.h,t.l,false),p(v.h,h.l,t.h,true)};
}

using A=std::array<R,6>;
R plusK(R v,R w,R t){
 return {v.l>=w.l?v.l:kplus(v.l,w.l,t.h,false),v.h>=w.h?v.h:kplus(v.h,w.h,t.l,true)};
}
I gainup(I h,I v){return v<h?up((h-v)*(h-v),4*h):0;}
// Missing gains of ballots 5 and 6 after 4:0 or 4:1.
I correction(R v,int r,int l,const R*seq,R t,bool high){
    R w=*seq;
    if(r+l==4&&r==4){
        I tail[]={high?w.h:w.l,high?seq[1].h:seq[1].l};
        return high?future(v.l,t.l,tail,2):missing(v.h,t.h,tail,2);
    }
    if(r+l==5)return (r==4||l==4)?(high?gainup(w.h,v.l):g(w.l,v.h)):0;
    if(r+l==4&&r==l)return 0;
    R P=prob(v,w,t);
    I x=correction(plusK(v,w,t),r+1,l,seq+1,t,high);
    I y=correction(km(v,w,t),l+1,r,seq+1,t,high);
    I a=(high?(x>y):(x<y))?P.h:P.l;
    return high?up(a*x+(S-a)*y,S):down(a*x+(S-a)*y,S);
}
I lower(const A&a,R t,int k=6){
    I b[6];for(int i=0;i<6;++i)b[i]=a[i].l;
    I f=b[0]/4+missing(up(b[0],2),t.h,b+1,k-1);
    if(k<=5)return f;
    return f-correction(half(a[0]),1,0,&a[1],t,true);
}

