#define N7_FOURINC_HELPERS_ONLY
#include "../seven_fourinc/verify.cpp"
namespace s4two {
static_assert(4*S==bounds::S);
// Same opening transport and conditional slopes as seven_fourinc.
// The complete through-five score is split into the moment term and
// the ballot-three history correction below. Only d,e remain after that.
struct Swap:increasing::Swap{
 I go(Pair v,Weights r,int k,int m,R ja,R jb){
    if(abs(m)+2+k>=8||max(r.a.h,r.b.h)==0)return 0;
    R h=tail[k]; // k=0,1,2,3,4 at ballots 3 through 7
    if(min(v.a.l,v.b.l)>=h.h)return go(v,r,k+1,m+1,ja,jb);

    R d(0);
    if(k>=3){
      R a=gain(v.a,h),b=gain(v.b,h),g=v.d*slp(v.a,v.b,h);
      d=meet(r.d*b-r.a*g,r.d*a-r.b*g);
      if(k==4)return d.l;
    }
    if(k==1){
      // L is the nonlinear remainder of M_1. Loss applies on confirmation:
      // both sides at unanimity, otherwise only above c.
      R c=tail[2];
      auto L=[&](R x){R u=t*x;
         return sq(x)*t*(16-t*(8-sq(t))-u*(12-4*t+sq(t)))/(16*(sq(2-u)-t*u));
      };
      R x=sq(v.a),y=sq(v.b);
      R dx=(v.a+v.b)*v.d;
      R A=(12-4*t+sq(t))/16;
      R dl=dx*plus(slope(hull(x,y),1)-A);
      R l=meet(r.d*L(y)+r.a*dl,r.d*L(x)+r.b*dl);
      Pair f=bypass(v,h,1);
      R p=prob(v.a,h,t,1),q=prob(v.b,h,t,1);
      R dp=v.d*(2+t*(1-sq(v.a)-v.a*v.b-sq(v.b)))/4;
      R w=meet(r.d*p+r.b*dp,r.d*q+r.a*dp);
      R u=f.a-c,F=f.b-c;
      R g=f.d*(u+F);
      if(m!=3){
        R U=plus(u),V=plus(F);
        g=meet(f.d*R(min(u.l,F.l)>=0?U.l+V.l:0,U.h+V.h),f.d*2*hull(U,V));
        u=U;F=V;
      }
      auto square=[](R b){return sq(plus(b))+sq(plus(0-b));};
      R loss=meet(w*square(F)+r.a*p*g,w*square(u)+r.b*q*g);
      d=(l-loss)/(2*c);
    }

    R u=cap(v.a,h),z=cap(v.b,h);
    R p=prob(u,h,t,1),q=prob(z,h,t,1);
    R ra=R(0,up(3*ja.h,4)),rb=R(0,up(3*jb.h,4));
    if(h.l>0){
       R f=plus((2+t*(sq(h)-sq(u)-u*z-sq(z)))/(4*h));
       if(max(v.a.h,v.b.h)>h.l)f.l=0;
       ra=meet(ra,r.a*f);rb=meet(rb,r.b*f);
    }
    ra=ra*v.d;rb=rb*v.d;
    if(Dlt.l>0){R dp=(q-p)/Dlt;ra=meet(ra,r.a*dp);rb=meet(rb,r.b*dp);}
    R dr=meet(r.d*q+ra,r.d*p+rb),ds=meet(r.d*(1-q)-ra,r.d*(1-p)-rb);
    return d.l+go(bypass(v,h,1),{r.a*p,r.b*q,dr},k+1,m+1,ja,jb)
         +go(bypass(v,h,-1),{r.a*(1-p),r.b*(1-q),ds},k+1,1-m,ja,jb);
 }
 I diff(Cube b){
    auto [h,x,z,c,d,e,T]=b;
    t=T;Dlt=1-x;high=true;
    tail[0]=z;tail[1]=1;tail[2]=c;tail[3]=d;tail[4]=e;
    // The three-voter slope below uses this->t. The opening uses t=T*h^2.
    R m(S/2,S/2);R t=cut(T*sq(h),0,S);
    R V=bias(m,x,t,1),U=bias(x/2,1,t,1),f=bias(m,x,t,-1),a=bias(x/2,1,t,-1);
    R P=prob(x/2,1,t,1),Q=prob(m,x,t,1);
    R L=(1+1/x)*(8-t*(1+sq(x)))/32;
    R DD=2*(24-t*(2*sq(x)+7*x+2))/((8-t*x*(2+x))*(8-t*(2*x+1)));
    R DV=2*(8-t*(2*sq(x)+x+2))/((8+t*(1-sq(1-x)))*(8+t*(2*x-1)));
    R s=slope(sq(h*V),z),g=slope(sq(h*f),z);
    R u=right(t),v=right(x);
    R F=(1+x)/16*(1-u*(1+(1-u)*sq(v))/4);
    R G=sq(h)/2*(s*F-plus(s-g)*(1-Q)*DD*(f+a));
    I A=go({h*V,h*U,h*DV},{Q,P,0-L},0,2,Q/(h*V),P/(h*U));
    I E=go({h*f,h*a,h*DD},{1-Q,1-P,L},0,0,sq(D(0-m,x,t))/(4*x*h),sq(D(0-x/2,1,t))/(4*h));
    return (G*(12-4*T+sq(T))/(16*c)).l+A+E;
 }
};
bool reverse_panel;
bool direct(Cube a){
 using bounds::R;using bounds::B;using bounds::A;using bounds::S;using bounds::I;using bounds::up;using bounds::future;
 B box;a[1]=a[0]*a[1];
 for(int i=0;i<7;i++)box[i]=R(4*a[i].l,4*a[i].h);
 auto [x,y,z,c,d,e,t]=box;
 R seq[]={y,z,1,R(c.h,c.h),R(d.h,d.h),R(d.h,d.h)};
 I u[]={y.h,z.h,S,c.h,d.h,d.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 R m(max(y.l,d.l),max(y.h,d.h)),n(min(y.l,d.l),min(y.h,d.h));
 R low=reverse_panel?c:z,high=reverse_panel?z:c;
 A l={x,low,high,1,m,n},r={d,low,high,1,x,y},p={y,low,high,1,R(max(x.l,d.l),max(x.h,d.h)),R(min(x.l,d.l),min(x.h,d.h))};
 if(lower(l,t,4)>val||lower(r,t,4)>val)return true;
 val-=loss(half(x),1,0,seq,t);
 return lower(l,t)>val||lower(r,t)>val||lower(p,t)>val;
}
I count,dep_max,ts,td;
void probe(Cube b,int dep=0){
 auto &[x,w,z,c,d,e,t]=b;
 x.l=max(x.l,down(9*S*S,64*w.h));
 w.l=max(w.l,down(9*S*S,64*x.h));
 if(reverse_panel){c.h=min(z.h,c.h);z.l=max({z.l,c.l,8*S/13});}
 else {z.h=min(z.h,c.h);c.l=max(z.l,c.l);}
 e.h=min(e.h,d.h);d.l=max(e.l,d.l);
 for(auto a:b)if(a.l>a.h)return;
 if(++count>50000000||dep>=65){
   printf("[FAIL] count%lld dep%d",count,dep);for(auto a:b)printf(" %.4f:%.4f",double(a.l)/S,double(a.h)/S);puts("");exit(1);}
 dep_max=max<I>(dep,dep_max);
 if((reverse_panel||x.h<=3*S/8)&&s4two::direct(b)){td++;return;}
 if((reverse_panel&&c.h<=11*S/16?increasing::Swap{}.diff(b):Swap{}.diff(b))>0){ts++;return;}
 int w0[]={5,4,3,4,3,1,1},w1[]={4,5,4,5,5,1,1};
 int w2[]={25,10,30,40,10,1,10};
 int* weights=reverse_panel?w2:x.h<=3*S/8?w0:w1;
 int k=0;for(int i=1;i<7;i++)if(weights[i]*(b[i].h-b[i].l)>weights[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2; check(mid>b[k].l);Cube a=b;b[k].l=a[k].h=mid;
 probe(a,dep+1);probe(b,dep+1);
}
}

#ifndef S4TWO_TEST
int main(){
 R w(0,S/2),h(S/2,S),u(0,S);
 for(int panel:{0,1}){
 s4two::reverse_panel=panel;
 s4two::count=s4two::dep_max=s4two::ts=s4two::td=0;
 for(int i:{1,2,3})for(int k:{4,5,6,7}){
   s4two::probe({R(max(9*S/64,i*S/8),(i+1)*S/8),h,R(k*S/8,(k+1)*S/8),R(panel?S/2:8*S/13,S),w,w,u});
 }
 printf("[PASS] opening reversal or direct, visits %lld depth %lld swap %lld direct %lld\n",
    s4two::count,s4two::dep_max,s4two::ts,s4two::td);
 fflush(stdout);
 }
}
#endif
