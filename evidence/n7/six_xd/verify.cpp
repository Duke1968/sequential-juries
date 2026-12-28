#define ABOVE_FIRST
#include "../six_thirdx/verify.cpp"
struct Xd:ThirdX {
 R m(R h){R b=right(t*sq(h));return (12-4*b+sq(b))/16;}
 bool cmp(Box B){
    x=B[0];R y=B[1],z=B[2],c=B[3];d=B[4];t=B[5];
    if(y.l==0||z.l==0||d.h>2*y.l)return false;
    Dlt=plus(d-x);w[2]=c;w[3]=d;
    I ans=((d+x)*m(y)*m(z)/8).l;
    R U=x/2,V=d/2;
    for(int i:{1,-1}){
       R u=bias(U,y,t,i),v=bias(V,y,t,i);
       R p=prob(U,y,t,i),q=prob(V,y,t,i);
       R du=i*(1-t*mean(u,v)*(y-i*(U+V)))/(::D(i*U,y,t)+::D(i*V,y,t));
       R dp=i*(2+t*(sq(y)-sq(U)-U*V-sq(V)))/(8*y);
       for(int j:{1,-1}){
          R a=bias(u,z,t,j),b=bias(v,z,t,j);
          R f=prob(u,z,t,j),g=prob(v,z,t,j);
          R da=j*du*(1-t*mean(a,b)*(z-j*(u+v)))/mean(::D(j*u,z,t),::D(j*v,z,t));
          R df=j*du*(2+t*(sq(z)-sq(u)-u*v-sq(v)))/(4*z);
          R dm=dp*f+q*df;
          int l=i==1?1+2*j:1;
          for(int e:{1,-1}){
             int m=1+e*l;if(m==4)continue;
             R k=bias(a,1,t,e),kk=bias(b,1,t,e);
             R h=prob(a,1,t,e);
             R dk=e*da*(1-t*mean(k,kk)*(1-e*(a+b)))/mean(::D(e*a,1,t),::D(e*b,1,t));
             R dh=e*da*(2+t*(1-sq(a)-a*b-sq(b)))/4;
             R mass=dm*h+q*g*dh;
             Pair r=run({k,kk,dk},2,m,p*f*h,p*f*sq(::D(e*a,1,t))/4);
             ans+=r.d.l+(mass*r.b).l;
          }
       }
    }
    return ans>0;
 }
};
bool direct(Box o,int j){
 using R0=capped::R;
 capped::A v;
 for(int i=0;i<6;i++)v[i]=R0(4*o[i].l,4*o[i].h);
 auto [x,y,z,c,d,t]=v;
 capped::A a={x,y,z,1,c,d};
 I u[]={y.h,z.h,capped::S,c.h,d.h};
 I val=capped::up(x.h,4)+capped::future(x.h/2,t.l,u,5);
 R0 r[3][3]={{y,d,c},{d,y,c},{d,c,y}};
 auto [e,f,g]=r[j];
 capped::A best={f,g,z,1,e,x};
 I low=capped::lower(best,t,4);
 if(low>val)return true;
 val-=correction(half(x),1,0,&a[1],t,false);
 if(low>val||lower(best,t)>val)return true;
 return lower({e,f,z,1,g,x},t)>val||lower({e,g,z,1,f,x},t)>val||
        lower({f,g,1,z,e,x},t)>val||lower({f,z,1,g,e,x},t)>val||lower({g,z,1,f,e,x},t)>val;
}
int inds[3][5]={{0,1,4,3,2},{0,4,1,3,2},{0,4,3,1,2}};
bool trim(Box &o,int j){
 int *q=inds[j];
 for(int i=1;i<5;i++)o[q[i]].l=max(o[q[i]].l,o[q[i-1]].l);
 for(int i=3;i>=0;i--)o[q[i]].h=min(o[q[i]].h,o[q[i+1]].h);
 for(auto v:o)if(v.l>v.h)return false;
 auto [x,y,z,c,d,t]=o;
 I m=S;
 for(int i:{1,-1}){
   R u=bias(x/2,y,t,i);
   for(int k:{1,-1}){
     R a=bias(u,z,t,k);
     int l=i==1?1+2*k:1;
     for(int h:{1,-1}){
       int v=1+l*h;
       if(v==4)continue;
       R b=bias(a,1,t,h);
       if(b.l>=c.h)continue;
       if(v==-2)m=min(m,bias(cap(b,c),c,t,1).l);
       else m=min(m,bias(cap(b,c),c,t,-1).l);
     }
   }
 }
 o[4].l=max(o[4].l,m);
 return o[4].l<=o[4].h;
}
int dim(Box o){
 const int weights[]={3,4,4,5,4,1};
 int k=0;
 for(int i=1;i<6;i++)if(weights[i]*(o[i].h-o[i].l)>weights[k]*(o[k].h-o[k].l))k=i;
 return k;
}
namespace ct{
#define ZC_HELPERS
#include "../six_zc/verify.cpp"
#undef ZC_HELPERS
int choice[3][3][6]={
 {{5,4,2,3,1,0},{1,4,2,3,5,0},{1,5,2,3,4,0}},
 {{1,4,2,3,5,0},{5,4,2,3,1,0},{5,1,2,3,4,0}},
 {{4,1,2,3,5,0},{5,1,2,3,4,0},{5,4,2,3,1,0}}
};
bool cent(A o,int i){
 auto [x,y,z,c,d,t]=o;
 if(y.l<S/10||z.l<S/4)return false;
 A a{x,y,z,1,c,d},b,c0,c1;
 R mt=pt((t.l+t.h)/2);
 int *q=choice[i][0];
 for(int j=0;j<6;j++)c0[j]=pt((a[j].l+a[j].h)/2);
 for(int j=0;j<6;j++)b[j]=a[q[j]],c1[j]=c0[q[j]];
 I tail[]={c0[1].h,c0[2].h,S,c0[4].h,c0[5].h};
 I up0=up(c0[0].h,4)+future(c0[0].h/2,mt.l,tail,5)-correction(half(c0[0]),1,0,&c0[1],mt,false);
 I v=4*(lower(c1,mt)-up0);
 for(int *s:{choice[i][1],choice[i][2]}){
   for(int j=0;j<6;j++)c1[j]=c0[s[j]];
   I vv=4*(lower(c1,mt)-up0);
   if(vv>v)q=s,v=vv;
 }
 for(int j=0;j<6;j++)b[j]=a[q[j]];
 if(v<=0)return false;
 auto f=Tree{a,t}.go();auto g=Tree{b,t}.go();
 a[3]=t;c0[3]=mt;
 for(int j=0;j<6;j++){
    v+=((g.grad[j]-f.grad[q[j]])*(a[q[j]]-c0[q[j]])).l;
    if(v<=0)return false;
 }
 return true;
}

}
bool center(Box o,int j){
 ct::A a;
 for(int k=0;k<6;k++)a[k]=ct::R(4*o[k].l,4*o[k].h);
 return ct::cent(a,j);
}

struct Small:Xd {
 bool prove(Box B){
    x=B[0];R y=B[1],z=B[2],c=B[3];d=B[4];t=B[5];
    if(y.l<S/8||d.h>S/4||t.h>3*S/4||d.h>y.l)return false;
    R u=bias(d/2,y,t,-1),r=bias(u,z,t,-1);
    if(c.l<bias(r,1,t,1).h+2*d.h)return false;
    R b=bias(d/2,y,t,1),f=bias(b,z,t,1);
    R q=prob(d/2,y,t,1),p=prob(b,z,t,1),a=prob(f,1,t,1);
    R e=1/(2-t*(d/2)*(y+d/2))/2;
    R g=e*(1+t*z*plus(2*b-z))/2;
    R h=g*(1+t*plus(2*f-1))/2;
    if(h.h>S)return false;
    R A=(2+t*sq(y))/(8*y)*p*a+e*(2+t*sq(z))/(4*z)*q*a+g*(2+t)/4*q*p;
    R den=2-2*t*sq(c);
    R pen=2*q*p*a*sq(h)+4*d*A;
    R terminal=p*a/2*(point((193*S+999)/1000)+h/(4*den))+A*4*d/27;
    return (m(y)*m(z)*m(1)/4-pen-terminal).l>0;
 }
};
bool small_case;
I seen=0,depth_Max=0,leaf[3];
void rec(Box o,int j,int dep=0){
 if(!trim(o,j))return;
 if(++seen>250000000||dep>85){
    printf("[FAIL] rank %d %lld %d",j,seen,dep);for(auto v:o)printf(" %.7g..%.7g",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 depth_Max=max<I>(depth_Max,dep);
 if(direct(o,j)){leaf[0]++;return;}
 if((small_case&&Small{}.prove(o))||Xd{}.cmp(o)){leaf[1]++;return;}
 if(center(o,j)){leaf[2]++;return;}
 int k=dim(o);I m=(o[k].l+o[k].h)/2;check(m>o[k].l);
 Box l=o;l[k].h=o[k].l=m;
 rec(l,j,dep+1);rec(o,j,dep+1);
}
int main(int argc,char**argv){
 R b(0,S);
 int first=argc==2?atoi(argv[1]):0;
 int last=argc==2?first:2;
 for(int r=first;r<=last;r++){
 check(r>=0&&r<=2);
 for(int i=0;i<4;i++){
    seen=depth_Max=leaf[0]=leaf[1]=leaf[2]=0;
    small_case=(r==1||(r==2&&i==3));
    rec({b,b,R(8*S/13,S),R(max<I>(S/16,i*S/4),(i+1)*S/4),b,b},r);
    printf("[PASS] rank %d chart %d %lld visits depth %lld direct %lld local %lld centered %lld\n",r,i,seen,depth_Max,leaf[0],leaf[1],leaf[2]);fflush(stdout);
 }
 }
}
