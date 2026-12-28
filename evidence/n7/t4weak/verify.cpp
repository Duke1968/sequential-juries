// Compare (x,y,z,1,c,d,e) with three direct rivals or a sixth-voter exchange.
// x < min(y,d), e < d, min(z,c) > 1/2. Integer endpoints in units of 2^-26.
#define R4MIDDLE_LIBRARY
#include "../r4middle/verify.cpp"
#undef R4MIDDLE_LIBRARY
#define T4ZC_PROBE
namespace hot {
#include "../t4zc/verify.cpp"
}
namespace deal {
using namespace middle;
// The moment comparison includes the fifth gain. Count only the last two here.
T after5(T x,R z,R d,R b,R e,R t,int m,bool active){
    auto [v,w,r]=x;
    if(v.l>=b.h&&w.l>=b.h)
        return {0,0,0};
    T value={0,0,0};
    R V=lo(v,b),W=lo(w,b);
    R D=active||(v.h<=b.l&&w.h<=b.l)?r:hull(r,0);
    R q=prob(V,b,t),p=prob(W,b,t);
    R dp=D*(2+t*(b*b-V*V-V*W-W*W))/(4*b);
    for(int i:{1,-1}){
        if(m*i==2)continue;
        T mass=i>0?T{q,p,dp}:T{1-q,1-p,0-dp};
        R K=i>0?plusK(V,b,t):km(V,b,t),J=i>0?plusK(W,b,t):km(W,b,t);
        R der=i*D*(1-t*mean(K,J)*(b-i*(V+W)))/mean(den(i*V,b,t),den(i*W,b,t));
        if(i>0){K=plusK(v,b,t);J=plusK(w,b,t);der=der+r-D;}
        value=value+prod(mass,finish({K,J,der},z,d,e,t,1+i*m));
    }
    return value;
}
bool second;
R alpha(R h,R t){R T=t*h*h;return (12-4*T+T*T)/16;}
R slope(R B,R t){
   R T=t*B,k=lo(1,t*(1-B)/(1-T));
   auto f=[](R T,R k){R A=1-T,D=4-k*T;return 1-A*(1+k)/D+k*A*(k-T)/(D*D);};
   return {f(pt(T.l),pt(k.h)).l,f(pt(T.h),pt(k.l)).h};
}
R square(R x){return {mul(x.l,x.l),mulup(x.h,x.h)};}
R sq(R x){return square(pos(x))+square(pos(0-x));}
// Return the slope of the weighted nonlinear correction, including stopping.
R loss5(T M,T Q,T P,T G,R c,R t,int m){
   R b=Q.a*Q.a,B=Q.b*Q.b;
   auto L=[&](R x){R u=t*x;
      return x*x*t*(16-t*(8-t*t)-u*(12-4*t+t*t))/(16*((2-u)*(2-u)-t*u));
   };
   R dl=(Q.a+Q.b)*Q.s*pos(slope(hull(b,B),t)-alpha(1,t));
   T l=prod(M,{L(b),L(B),dl});
   R u=G.a-c,v=G.b-c;
   R g=G.s*(u+v);
   if(m!=3){
      u=pos(u);v=pos(v);
      g=meet(G.s*R(min(u.l,v.l)>0?u.l+v.l:0,u.h+v.h),G.s*2*hull(u,v));
   }
   T loss=prod(prod(M,P),{sq(u),sq(v),g});
   return (l.s-loss.s)/c;
}
// F = 4(rho - 1/2)/M. Lower bound on (F_new - F_old)/(d-r).
I sec(Cube box){
    auto [x,y,H,c,d,e,t]=box;
    R r=second?y:x;
    // Decline wide ranges reaching both sides of the small-sixth shortcut.
    if(r.l<S/16&&r.h>S/8)return -S;
    R u=half(x),w=second?u:half(d),b=second?d:y;
    R L=1-t*u*u;
    R target=alpha(1,t)*alpha(H,t)*(second?L:alpha(y,t))*(d+r)/(4*c);
    I ans=target.l;
    for(int i:{1,-1}){
        R v=i*u,V0=i*w;
        R a=i>0?plusK(u,y,t):km(u,y,t),ap=i>0?plusK(w,b,t):km(w,b,t);
        R A=i>0?prob(u,y,t):1-prob(u,y,t),Ap=i>0?prob(w,b,t):1-prob(w,b,t);
        R dA=second?(0-i*u)*(2-t*(u*u+y*d))/(4*y*d):i*(2+t*(y*y-v*v-v*V0-V0*V0))/(8*y);
        R da=second?2*L/(den(v,y,t)*den(v,d,t)):i*(1-a*t*(y-v-V0))/(2*den(V0,y,t));
        for(int s:{1,-1}){
            R q=s>0?plusK(a,H,t):km(a,H,t),qp=s>0?plusK(ap,H,t):km(ap,H,t);
            R B=s>0?prob(a,H,t):1-prob(a,H,t),Bp=s>0?prob(ap,H,t):1-prob(ap,H,t);
            R V=s*a,U=s*ap;
            R dB=(2+t*(H*H-V*V-V*U-U*U))*s*da/(4*H);
            R dq=(1-q*t*(H-V-U))*s*da/den(U,H,t);
            T M=prod({A,Ap,dA},{B,Bp,dB});
            int m=1+s*(1+i);
            for(int k:{1,-1}){
                R g=k>0?plusK(q,1,t):km(q,1,t),gp=k>0?plusK(qp,1,t):km(qp,1,t);
                R p=k>0?prob(q,1,t):1-prob(q,1,t),pp=k>0?prob(qp,1,t):1-prob(qp,1,t);
                R z=k*q,Z=k*qp;
                R dp=(2+t*(1-z*z-z*Z-Z*Z))*k*dq/4;
                R dg=(1-g*t*(1-z-Z))*k*dq/den(Z,1,t);
                if(k>0)ans+=loss5(M,{q,qp,dq},{p,pp,dp},{g,gp,dg},c,t,m).l;
                if(1+k*m==4)continue;
                T path=prod(prod(M,{p,pp,dp}),after5({g,gp,dg},r,d,c,e,t,1+k*m,k<0));
                if(d.l>r.h)path.s=meet(path.s,(path.b-path.a)/(d-r));
                ans+=path.s.l;
            }
        }
    }
    return ans;
}

bool rev;
bool direct(Cube a){
 using hot::R;using hot::B;using hot::A;using hot::S;using hot::I;using hot::up;using hot::future;
 static_assert(hot::S==::S);
 B box;
 for(int i=0;i<7;i++)box[i]=R(a[i].l,a[i].h);
 auto [x,y,z,c,d,e,t]=box;
 R seq[]={y,z,1,R(c.h,c.h),R(d.h,d.h),R(d.h,d.h)};
 I u[]={y.h,z.h,S,c.h,d.h,d.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 R m=second?d:y,n=second?y:d;
 R low=rev?c:z,high=rev?z:c;
 A l={x,low,high,1,m,n},r={m,low,high,1,n,x},p={n,low,high,1,m,x};
 if(lower(l,t,4)>val||lower(r,t,4)>val||lower(p,t,4)>val)return true;
 val-=loss(half(x),1,0,seq,t);
 return lower(l,t)>val||lower(r,t)>val||lower(p,t)>val;
}
// Here x<d<y. Compare with y,low,high,1,d,x through six.
bool centered(Cube box){
 using hot::R;using hot::A;using hot::I;using hot::S;using hot::pt;using hot::Tree;
 hot::B bb;for(int j=0;j<7;j++)bb[j]=R(box[j].l,box[j].h);
 auto [x,y,z,c,d,e,t]=bb;
 A a={x,y,z,1,c,d},q,b,r;
 int ord[]={1,rev?4:2,rev?2:4,3,5,0};
 for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 for(int i=0;i<6;i++){b[i]=a[ord[i]];r[i]=q[ord[i]];}
 R mid=pt((t.l+t.h)/2);
 I gap=4*(lower(r,mid)-upper(q,mid));
 if(gap<=0)return false;
 auto f=Tree{a,t,true}.go(),g=Tree{b,t,false}.go();
 a[3]=t;q[3]=mid;
 for(int i=0;i<6;i++){
   int j=ord[i];
   gap+=((g.grad[i]-f.grad[j])*(a[j]-q[j])).l;
   if(gap<=0)return false;
 }
 return true;
}
long long seen,win,top,good;
constexpr I limit=160000000;
bool walk(Cube box,int depth=0){
    auto &[x,y,z,c,d,e,t]=box;
    R &m=second?y:d,&n=second?d:y,&h=rev?z:c,&l=rev?c:z;
    m.l=max(m.l,x.l);n.l=max(n.l,m.l);m.h=min(m.h,n.h);
    x.h=min(x.h,m.h);l.h=min(l.h,h.h);h.l=max(h.l,l.l);
    e.h=min(e.h,d.h);d.l=max(d.l,e.l);
    if(h.h<=13*S/16)m.l=max(m.l,3*S/16);
    for(R a:box)if(a.l>a.h)return true;
    top=max(top,(I)depth);
    if(++seen>limit||depth>96){
        printf("[FAIL] visits %lld wins %lld depth %d",seen,win,depth);
        for(auto a:box)printf(" %lld:%lld",a.l,a.h);
        puts("");return false;
    }
    if(direct(box)){win++;return true;}
    if(depth>=14&&sec(box)>0)return true;
    if(!second&&depth>=14&&centered(box)){good++;return true;}
    int w[]={5,5,6,6,5,0,1};
    int k=0;
    for(int i=1;i<7;i++)if(w[i]*(box[i].h-box[i].l)>w[k]*(box[k].h-box[k].l))k=i;
    I mid=(box[k].l+box[k].h)/2;
    check(mid>box[k].l);
    Cube left=box;
    left[k].h=box[k].l=mid;
    return walk(left,depth+1)&&walk(box,depth+1);
}
}
#ifndef T4WEAK_PROBE
int main(int argc,char **argv){
 using namespace deal;
 if(argc>2)return 2;
 for(int f=0;f<4;f++){
    if(argc==2){
        if(argv[1][0]<'0'||argv[1][0]>'3'||argv[1][1])return 2;
        if(f!=argv[1][0]-'0')continue;
    }
    rev=f&1;second=f&2;
    good=seen=win=top=0;
    R x(0,S/2),s(9*S/64,S/2),l(S/2,S),h(8*S/13,S),u(0,S);
    Cube box={x,s,rev?h:l,rev?l:h,s,x,u};
    if(!deal::walk(box))return 1;
    printf("[PASS] sixth promotion panel %d visits %lld direct %lld depth %lld centered %lld\n",f,seen,win,top,good);
    fflush(stdout);
 }
}
#endif
