#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using std::min;
using std::max;
using I=long long;
using W=__int128;
constexpr I S=1LL<<26;
void check(bool b){if(!b){puts("[FAIL] arithmetic");std::exit(1);}}
I floorq(I x,I y){check(y>0);return x<0?-((-x+y-1)/y):x/y;}
I ceilq(I x,I y){return -floorq(-x,y);}
struct R{
    I l,h;
    R(int n=0):l(S*n),h(l){}
    R(I a,I b):l(a),h(b){check(l<=h);}
};
R operator+(R a,R b){return {a.l+b.l,a.h+b.h};}
R operator-(R a,R b){return {a.l-b.h,a.h-b.l};}
R operator*(R a,R b){
    I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
    return {floorq(min(min(x,y),min(z,w)),S),ceilq(max(max(x,y),max(z,w)),S)};
}
R operator/(R a,R b){
    check(b.l>0);
    return {floorq(a.l*S,a.l>=0?b.h:b.l),ceilq(a.h*S,a.h>=0?b.l:b.h)};
}
R cut(R a,I l=0,I h=S){return {max(a.l,l),min(a.h,h)};}
R pt(I x){return {x,x};}
R half(R x){return {floorq(x.l,2),ceilq(x.h,2)};}
R den(R v,R w,R t){return 2+t*v*(w-v);}
R K(R v,R w,R t){return (w+v)/den(v,w,t);}
R P(R v,R w,R t){return (w+v)*den(v,w,t)/(4*w);}

R low(R a,R b){return {min(a.l,b.l),min(a.h,b.h)};}
R high(R a,R b){return {max(a.l,b.l),max(a.h,b.h)};}
R left(R a){return pt(a.l);}
R right(R a){return pt(a.h);}
R pos(R a){return high(0,a);}
R kpos(R u,R w,R t){
    return {K(left(u),left(w),right(t)).l,K(right(u),right(w),left(t)).h};
}
R kneg(R u,R w,R t){
    return {u.h>=w.l?0:K(0-right(u),left(w),left(t)).l,u.l>=w.h?0:K(0-left(u),right(w),right(t)).h};
}

R prob(R u,R w,R t){
    if(u.l>=w.h)return 1;
    return {P(left(u),right(w),left(t)).l,u.h>=w.l?S:min(S,P(right(u),left(w),right(t)).h)};
}

R join(R a,R b){return {min(a.l,b.l),max(a.h,b.h)};}
R sq(R a){return a*a;}
R full(R v,R a,R t){
    R s=v*v,m=1-t*s;
    R D=(1+a*a)*(1+m)+2*a*m-(1+a)*v*(1+m-t*a)-2*s;
    return m*m*D/(4*a*den(v,1,t)*den(v,a,t));
}
R U(R v,R a,R t){
    R z=(a-v)*(a+v);
    return 4*(1-a)*(1+v)-z-2*t*v*((a-v)*(a-v)+2*v*(1-a*v))-t*t*v*v*z;
}
R clipH(R v,R a,R t){
    return (a-v)*U(v,a,t)/(4*a*den(v,a,t)*(1-a));
}
R active(R b,R a,R t,int sign){
    R v=sign*b,k=sign>0?kpos(b,1,t):kneg(b,1,t);
    R H=full(v,a,t);
    if(k.h<=a.l)return pos(H);
    if(k.h>=S)return 0; // Only the lower endpoint is used.
    R cap=clipH(v,low(a,pt(k.h)),t);
    if(k.l>=a.h)return pos(cap);
    return pos(join(cap,H));
}
I hm(R b,R a,R t){
    if(b.h>=S||a.l==0)return 0;
    I lo=S;
    if(b.h>=a.l)lo=((sq(1-b)+(1-prob(b,1,t))*sq(pos(a-kneg(b,1,t)))/a)/(1-left(a))).l;
    if(b.l<=a.h)lo=min(lo,active(low(b,right(a)),high(a,left(b)),t,-1).l);
    return lo;
}
// Sign j=1 split after two. Sign j=-1 dissent after an agreed pair.
bool test(R v,R a,R d,R t,int j,R alpha,R target){
    R r=kpos(v,1,t),s=kneg(v,1,t),P=prob(v,1,t),Q=1-P;
    R m=j==1?s:r,M=j==1?r:s;
    R L=t*d*d;
    I h=hm(M/d,a,L);
    if(j<0&&alpha.h>0){
        if(s.h>=(a*d).l)return false;
        target=target-alpha*Q/P*active(s/d,a,L,1);
    }
    R extra=(j==1?P/Q:Q/P)*pt(h)-target;
    if(m.l>=(a*d).h)return extra.l>=0;
    R b=low(m/d,1);
    if(b.l>a.h)return extra.l>=0;
    if((L.h==S&&b.h==S)||(extra.l<0&&m.h>=(a*d).l))return false;
    b.h=min(b.h,a.h);a.l=max(a.l,b.l);
    R one=1-L*b*b;
    R diff=pos(a-b)*(a+b);
    // Two-consecutive-vote formula for the tied comparison.
    R Hm=active(b,a,L,-1);
    if((Hm+extra).l>=(1-b*b/a).h)return true;
    R Hp=active(b,a,L,1);
    if((Hm+(1+(j==1?alpha:R(0)))*Hp+extra).l>=(1-b*b/a).h)return true;
    if(b.h>=S-4||a.l==0)return false;
    // Discard the confirming gain after the stronger vote.
    R F=diff*one*one/(den(b,a,L)*den(0-b,a,L));
    if(a.h<S){
        R left_gain=(1-a)*((j==1?alpha:R(0))*Hp+extra);
        R k=kneg(b,1,L);
        R right_gain=(1-prob(b,1,L))*sq(pos(a-k))/a;
        if((left_gain+right_gain).l>=F.h)return true;
        if(j==1&&extra.l>=0&&kpos(b,1,L).l>=a.h&&
            (alpha*U(b,a,L)*den(0-b,a,L)).l>=(4*a*(a+b)*one*one).h)return true;
    }


    // Divide the exact second moment difference and remove any clipped gains.
    R D1=den(b,1,L)*den(0-b,1,L),Da=den(b,a,L)*den(0-b,a,L);
    R F1=(1-b*b)*one*one/D1;
    R increase=4*one*one*one/(D1*Da);
    R gain=F1+a*(1+a)*increase-a+b*b;
    R k=kpos(b,1,L),u=kneg(b,1,L);
    R loss=0;
    if(k.h>a.l){
        R q=prob(b,1,L);
        loss=q*sq(pos(k-a))/(1-low(a,right(k)))+(1-q)*sq(pos(u-a))/(1-low(a,right(u)));
    }
    return (gain-loss+a*((j==1?alpha:R(0))*Hp+extra)).l>=0;
}
using Box=std::array<R,4>;
I n=0,depth=0,total=0,deep=0;
bool attempt(Box b,int sign,I A,int dep=0){
    auto [v,a,d,t]=b;
    if(v.l>kpos(half(1),1,t).h)return true;
    if(++n>10000000||dep>70){
        printf("[FAIL] nodes %lld depth %d sign %d A%lld",n,dep,sign,A);for(R q:b)printf(" %.7f-%.7f",q.l*1./S,q.h*1./S);puts("");return false;
    }
    depth=max<I>(dep,depth);
    if(test(v,a,d,t,sign,(sign==1||sign==-2)?R(A*S/100,A*S/100):R(0),
        (sign==1||sign==-2)?R(0):pt(ceilq(A*S,100))*(1-prob(v,1,t))/prob(v,1,t)))return true;
    int weight[]={6,4,6,1};
    int k=0;for(int j=1;j<4;j++)if((b[j].h-b[j].l)*weight[j]>(b[k].h-b[k].l)*weight[k])k=j;
    I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
    Box c=b;c[k].h=b[k].l=m;
    return attempt(c,sign,A,dep+1)&&attempt(b,sign,A,dep+1);
}
void cover(int j,int vl,int vh,int al,int ah,int dl,int dh,int coeff){
    n=depth=0;
    auto p=[](int l,int h){return R(l*S/1000,(h*S+999)/1000);};
    check(attempt({p(vl,vh),p(al,ah),p(dl,dh),p(0,1000)},j,coeff));
    total+=n;deep=max(deep,depth);
}
R confirm(R u,R w,R t){
    I a=u.l>=w.l?u.l:K(left(u),left(w),right(t)).l;
    I b=u.h>=w.h?u.h:K(right(u),right(w),left(t)).h;
    return {a,b};
}
R q(R v,R t){return 1-prob(v,1,t);}

I depmax;

constexpr int cap[]={300,350,375,400,425,450,475,500,525,550,575,600,625,650,675,700,750};
struct Case {int g,h;int a[17];};
int slope(I x,Case v){
    if(x*100<=24*S)return 0;
    for(int j=0;j<17;j++)if(x*1000<=cap[j]*S)return v.a[j];
    return v.a[16];
}
bool good(Box b,Case e){
    auto [x,y,z,t]=b;
    R P=prob(x,y,t),v=confirm(x,y,t),u=kneg(x,y,t);
    R A=prob(v,z,t),B=prob(u,z,t);
    R m=confirm(v,z,t),l=confirm(u,z,t),s=kneg(u,z,t),h=kneg(v,z,t);
    s.h=min(s.h,S/2);h.h=min(h.h,S/2);
    if(s.h*100<=24*S)return true;
    int k=slope(l.h,e),i=slope(s.h,e);
    if(k+i<100)return true;
    R F=100*A*q(m,t);
    if(h.l*1000>=e.h*S)F=F+e.g*(1-A)*q(h,t);
    R g1=slope(l.h,e)*q(l,t),g2=slope(s.h,e)*q(s,t);
    R G=pt(max((left(B)*g1+(1-left(B))*g2).h,(right(B)*g1+(1-right(B))*g2).h));
    return (P*F).l>((1-P)*G).h;
}

bool run(Box b,Case e,int dep=0){
 n++;depmax=max<I>(depmax,dep);
 if(good(b,e))return true;
 if(n>4000000||dep>=73){
    printf("[FAIL] n%lld d%d",n,dep);for(R v:b)printf(" %.7f:%.7f",v.l*1./S,v.h*1./S);puts("");return false;
 }
 int w[]={4,3,3,1};
 int k=0;for(int i=1;i<4;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 Box c=b;I mid=(b[k].h+b[k].l)/2;check(mid>b[k].l);c[k].h=b[k].l=mid;
 return run(c,e,dep+1)&&run(b,e,dep+1);
}

// The relative chance of a confirmation and then dissent increases in the input.
I deriv_vis=0;
void increasing(R v,R z,R t,int dep=0){
    if(v.l>z.h)return;
    check(dep<66&&++deriv_vis<5000000);
    v.h=min(v.h,z.h);z.l=max(z.l,v.l);
    R m=kpos(v,z,t);
    R A=(z+v)*den(v,z,t)/4;
    R B=(2+t*(z*z-3*v*v))/4;
    R C=(2+t*((2*v-z)*z+v*v))/(den(v,z,t)*den(v,z,t));
    R f=(2+t*(1-3*v*v))/4,g=(2+t*(1-3*m*m))/4;
    if(((B*q(v,t)+A*f)*q(m,t)-A*g*C*q(v,t)).l>=0)return;
    I a=v.h-v.l,b=z.h-z.l,c=t.h-t.l;
    if(a>=b&&a>=c/2){
      I i=(v.l+v.h)/2;check(i>v.l);
      increasing({v.l,i},z,t,dep+1);increasing({i,v.h},z,t,dep+1);
    }else if(b>=c/2){
      I i=(z.l+z.h)/2;check(i>z.l);
      increasing(v,{z.l,i},t,dep+1);increasing(v,{i,z.h},t,dep+1);
    }else{
      I i=(t.l+t.h)/2;check(i>t.l);
      increasing(v,z,{t.l,i},dep+1);increasing(v,z,{i,t.h},dep+1);
    }
}

// Check the continuation bounds in each ability range.
void verify_values(const Case (&table)[4]){
    int limits[][4]={{125,1000,125,570},{125,720,570,800},
                     {720,1000,570,600},{720,1000,600,800}};
    cover(1,0,240,125,1000,125,1000,0);
    for(int i=0;i<4;i++){
        auto [l,h,b,d]=limits[i];
        int start=240;
        for(int j=0;j<17;j++){
            cover(1,start,cap[j],l,h,b,d,table[i].a[j]);
            start=cap[j];
        }
    }
    cover(-1,0,500,125,1000,500,880,0);
    cover(-1,150,500,720,1000,570,600,11);
    cover(-1,80,500,720,1000,600,800,24);
    cover(1,0,500,125,1000,800,1000,0);
    cover(1,500,750,125,1000,800,1000,99);
    cover(-1,0,380,125,1000,880,1000,0);
    cover(-1,380,500,125,720,880,1000,0);
    cover(-2,380,500,720,1000,880,1000,99);
    cover(1,500,687,720,1000,880,1000,0);
    printf("[PASS] fourth-place suffix comparison, %lld continuation nodes depth %lld\n",total,deep);
}
int main(){
    increasing(R(0,3*S/4),R(0,S),R(0,S));
    printf("[PASS] derivative %lld intervals\n",deriv_vis);
    Case all[]={{0,0,{0,12,15,21,30,36,41,44,49,53,57,61,65,68,71,73,75}},
{0,0,{0,16,20,26,32,36,41,45,48,51,55,58,62,64,65,67,68}},
{27,150,{0,15,24,30,36,40,46,50,55,59,62,65,69,73,75,76,78}},
{60,80,{18,39,46,50,56,61,65,70,75,80,85,89,92,96,99,99,99}}};
    verify_values(all);
    int j=0;
    for(Case e:all){
      n=depmax=0;
      check(run({R(0,S/2),R(0,S),R(0,S),R(0,S)},e));printf("[PASS] case %d n%lld d%lld\n",j,n,depmax);
      j++;fflush(stdout);
    }
}
