#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main earlier
#include "../five_positions/fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

R both(R a,R b){return {min(a.l,b.l),max(a.h,b.h)};}

I gainlo(I a,I u){if(a<=u)return 0;return down((a-u)*(a-u),a);}
I gainhi(I a,I u){if(a<=u)return 0;return up((a-u)*(a-u),a);}
R gain(R a,R u){return R(gainlo(a.l,u.h),gainhi(a.h,u.l));}
R mix(R p,R a,R b){return R(mixlo(p,a.l,b.l),-mixlo(p,-a.h,-b.h));}
I sec(I a,I u,bool hi){
 if(a>=u){if(!a)return S;return S-(hi?down(u*u,a):up(u*u,a));}
 return hi?up((S-u)*(S-u),S-a):down((S-u)*(S-u),S-a);
}
R L(R a,R u){return R(sec(a.l,u.h,false),sec(a.h,u.l,true));}
// Derivatives used only in the fully active leader-favored corner.
struct T {
 R v,d[4];
 T(I n=0):v(n),d{}{}
 T(R y,int k):v(y),d{}{if(k>=0)d[k]=R(1);}
};
T operator+(const T&a,const T&b){T c;c.v=a.v+b.v;for(int i=0;i<4;i++)c.d[i]=a.d[i]+b.d[i];return c;}
T operator-(const T&a,const T&b){T c;c.v=a.v-b.v;for(int i=0;i<4;i++)c.d[i]=a.d[i]-b.d[i];return c;}
T operator*(const T&a,const T&b){T c;c.v=a.v*b.v;for(int i=0;i<4;i++)c.d[i]=a.d[i]*b.v+a.v*b.d[i];return c;}
T operator/(const T&a,const T&b){T c;c.v=a.v/b.v;for(int i=0;i<4;i++)c.d[i]=(a.d[i]-c.v*b.d[i])/b.v;return c;}
template<class U> U leading(U u,U w,U e,U t){
 // Old and new affirmer magnitudes; then old and new dissenter magnitudes.
 U X=2+t*u*(w-u),Y=2+t*u*(1-u),Z=2-t*u*(w+u),W=2-t*u*(1+u);
 U a=(w+u)/X,b=(1+u)/Y,c=(w-u)/Z,d=(1-u)/W;
 U delta=2*(1-t*u*u),dr=delta/(X*Y),ds=delta/(Z*W);
 U D=2-t*a*(e+a),E=2-t*b*(e+b);
 U r=(e-a)/D,s=(e-b)/E;
 U sr=(2+t*(a*b-e*(a+b)-e*e))/(D*E);
 U pp=(2+t*(e*e-a*a-a*b-b*b))/(4*e);
 U q=(e-b)*E/(4*e);
 U first=dr*((2*e+a+b)/(2*e)-pp*(1+r*r)-q*(s+r)*sr)+q*(s*s/w-1);
 U B=t*e*e,C=t*c*c,F=t*d*d;
 U Dc=4-(4+B)*C+C*C,Dd=4-(4+B)*F+F*F;
 U sec=(12-4*B+B*B-(8+B)*(C+F)+(5+4*B)*C*F)/(Dc*Dd);
 U mc=(e*e+(3-2*B)*c*c-2*C*c*c)/Dc,md=(e*e+(3-2*B)*d*d-2*F*d*d)/Dd;
 U second=md/w-1+(c+d)*ds*sec;
 U dif=(e+a)*(e+a)/(2*e)+(e-a)*D*(1+r*r)/(4*e)-1-mc;
 return ((1+u)*Y*first+(1-u)*W*second-u*(2-t*(w+u*u))*dif/w)/4;
}
bool corner(R u,R w,R e,R t){
 if(u.h>S/4||w.l<3*S/4||e.l<5*S/8)return false;
 R a[]={u,w,e,t},b[]={u,w,e,t};
 for(int i=0;i<4;i++)b[i]=R((a[i].l+a[i].h)/2,(a[i].l+a[i].h)/2);
 R c=leading(b[0],b[1],b[2],b[3]);
 if(c.l<=0)return false;
 T s=leading(T(u,0),T(w,1),T(e,2),T(t,3));
 for(int i=0;i<4;i++)c=c+(a[i]-b[i])*s.d[i];
 return c.l>0;
}

// Modes 0, 1, 2 respectively represent leader-favored 2-1,
// trailer-favored 2-1, and 3-0 unanimity.
struct Walk{
 R u,w,e,t;
 R inc(R v,R h,R T){
    if(v.l>=h.h)return 0;
    R k=T*sq(v);
    return (sq(h)-sq(v))*sq(1-k)/(sq(2-k)-k*T*sq(h));
 }
 R old(R v,bool full){
    if(full) return gain(1,v)+R(inc(right(v),left(e),right(t)).l,inc(left(v),right(e),left(t)).h);
    if(v.l>=e.h)return 0;
    R k=left(v),h=right(e);
    I upper=(gain(h,k)+prob(k,h,t,-1)*gain(1,bias(k,h,t,-1))).h;
    I lower=0;
    if(v.h<e.l){
      k=right(v);h=left(e);
      lower=(gain(h,k)+prob(k,h,t,-1)*gain(1,bias(k,h,t,-1))).l;
    }
    return {lower,upper};
 }
 R row(R v,bool full,bool secant){
    R copy=full?(secant?L(w,v):gain(w,v)):R(0);
    if(v.l>=e.h)return copy;
    auto r=upper(v,e.h),h=lower(e,v.l);
    R p=prob(r,h,t,1),s=bias(r,h,t,-1),a=0;
    if(full){
      R k=bias(r,h,t,1);
      a=secant?L(w,k):gain(w,k);
    }
    R val=mix(p,a,secant?L(w,s):gain(w,s));
    if(!secant)val=val+gain(h,r);
    if(v.h>=e.l)val=both(val,copy);
    return val;
 }
 R quot(R v,R V,bool full){
    if(full){
       R B=right(t)*sq(right(e));
       R f=(12-4*B+sq(B))/16+9*left(t)*sq(left(v))/32;
       if(v.l>=e.h)f=1;
       return 2-(v+V)*f;
    }
    if(v.l>=e.h)return 0;
    check(e.l>=S/64);
    R a=upper(v,e.h),b=cap(V,e),h=lower(e,v.l);
    R s=bias(a,h,t,-1),r=bias(b,h,t,-1);
    R Lp=2-(a+b)/h;
    R A=(2+t*(sq(h)-sq(a)-a*b-sq(b)))*sq(1-r);
    R B=plus(h-a)*plus(2+t*(a*b-h*(a+b)-sq(h)))*(2-s-r)/D(0-b,h,t);
    return Lp+(A-B)/(4*h);
 }
 I loss(R v,R V,R d,bool full,R before,R after){
    I best;
    if(w.h<S)best=(plus(before-after)/(1-w)).h;
    else best=1000000000LL*S;
    if(!full&&v.l>=e.h)return 0;
    if(!full&&e.l<S/64)return best;
    R k=quot(v,V,full);
    return min(best,(d*k+row(V,full,true)).h);
 }
 bool active(int mode,R limit){

    R r=bias(u,w,t,1),s=bias(u,w,t,-1);
    R a=bias(u,1,t,1),b=bias(u,1,t,-1);
    R p=prob(u,w,t,1),h=prob(u,1,t,1);
    R F=old(r,mode==1),G=old(s,mode==0);
    R f=row(a,mode==1,false),g=row(b,mode==0,false);
    R Z=L(w,u);
    if(((Z-limit)*(1-w)+mix(h,f,g)-mix(p,F,G)).l>0)return true;
    if(!w.l)return false;
    R n=2*(1-t*sq(u));
    R A=n/(D(u,w,t)*D(u,1,t)),B=n/(D(0-u,w,t)*D(0-u,1,t));
    R Lp=plus(u*(2-t*(w+sq(u)))/(4*w));
    I c=loss(r,a,A,mode==1,F,f),d=loss(s,b,B,mode==0,G,g);
    if(max(c,d)>100*S)return false;
    return (Z-limit+Lp*(g-f)).l+mixlo(p,-c,-d)>0;
 }
 bool copy(int mode,R limit){
    R a=bias(u,1,t,1),b=bias(u,1,t,-1);
    R h=prob(u,1,t,1);
    R f=row(a,mode==1,false),g=row(b,mode==0,false);
    return (gain(1,u)+mix(h,f,g)-(old(u,mode==1))-(1-w)*limit).l>0;
 }
 // After three unanimous votes and a dissent, another
 // confirmation supports the trailer, so only confirmation
 // leaves the last ballot live.
 R trailer(R v,R h,bool secant){
    R copy=secant?L(h,v):gain(h,v);
    if(v.l>=e.h)return copy;
    R u0=upper(v,e.h),E=lower(e,v.l);
    R p=prob(u0,E,t,1),r=bias(u0,E,t,1);
    R val=secant?p*L(h,r):gain(E,u0)+p*gain(h,r);
    return v.h>=e.l?both(val,copy):val;
 }
 bool unanimous(R limit,bool copied){
    R b=bias(u,1,t,-1);
    R g=trailer(b,w,false),q=prob(u,1,t,-1);
    if(copied)return (gain(1,u)+q*g-(1-w)*limit).l>0;
    check(u.h<=w.h&&u.l<=w.l);
    R v=bias(u,w,t,-1),p=prob(u,w,t,-1);
    R G=trailer(v,1,false);
    R Z=L(w,u)-limit;
    if((Z*(1-w)+q*g-p*G).l>0)return true;
    if(!w.l)return false;
    R H=2*(1-v);
    if(v.l<e.h){
       R x(v.l,min(b.h,e.h)),E=lower(e,v.l);
       R P=prob(x,E,t,1),r=bias(x,E,t,1);
       R deriv=cap(1,(2+t*(sq(x)+2*x*E-sq(E)))/sq(D(x,E,t)));
       R out=2+2*P*deriv*(1-r);
       if(E.l)out=out-2*x/E;
       H=b.h>=e.l?big(H,out):out;
    }
    R d=2*(1-t*sq(u))/(D(0-u,w,t)*D(0-u,1,t));
    R dQ=plus(u*(2-t*(w+sq(u)))/(4*w));
    return (Z+dQ*g-p*(H*d+trailer(b,w,true))).l>0;
 }
 bool run(int mode){
    R base=w.l>=S/2?R(19)/100:R(1)/10;
    R limit=mode==0?R(0):mode==1?0-base:base*(u.l>S/2?(1-left(u))/left(u):R(1));
    if(mode==2){
       if(u.h>=w.l&&!Walk{lower(u,w.l),upper(w,u.h),e,t}.unanimous(limit,true))return false;
       return u.l>=w.h||Walk{upper(u,w.h),lower(w,u.l),e,t}.unanimous(limit,false);
    }
    if(u.h>=w.l&&!Walk{lower(u,w.l),upper(w,u.h),e,t}.copy(mode,limit))return false;
    if(u.l<w.h&&!Walk{upper(u,w.h),lower(w,u.l),e,t}.active(mode,limit))return false;
    return true;
 }
};
using Box=std::array<R,4>;
void visit(Box a,int mode,int level=0){
 ++nodes;
 if((mode==0&&corner(a[0],a[1],a[2],a[3]))||Walk{a[0],a[1],a[2],a[3]}.run(mode)){leaves++;deep=max<I>(deep,level);return;}
 if(level>68||nodes>5000000){
   printf("[FAIL] mode%d %lld depth%d",mode,nodes,level);
   for(auto v:a)printf(" %.6g..%.6g",double(v.l)/S,double(v.h)/S);
   puts("");exit(1);
 }
 int k=0,b[]={4,3,3,1};for(int i=1;i<4;i++)if((a[i].h-a[i].l)*b[i]>(a[k].h-a[k].l)*b[k])k=i;
 auto c=a;I m=(a[k].l+a[k].h)/2;check(m>a[k].l&&m<a[k].h);
 a[k].h=c[k].l=m;
 visit(a,mode,level+1);visit(c,mode,level+1);
}
int main(){
 for(int mode:{2,1,0})for(int i=0;i<2;i++){
 nodes=deep=leaves=0;
 visit({R(0,mode==1?S/2:7*S/8),R(i*S/2,(i+1)*S/2),R(0,S),R(0,S)},mode);
 printf("[PASS] mode%d half%d %lld leaves depth%lld\n",mode,i,leaves,deep);fflush(stdout);
 }
}
