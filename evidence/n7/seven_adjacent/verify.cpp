#include "../seven_moment/moment.hpp"
#include <cmath>
#define OPENING_TESTS
#include "../seven_first/high.cpp"
struct Adj:Weighted{
 R moment3(R x,R z){
    R tl=left(t),X=sq(right(x)/2),y=tl*X,M=X+(1-X)*sq(1-y)/(sq(2-y)-tl*y);
    auto at=[&](R h){
       R u=tl*sq(left(x)/2),F=4*sq(1-u)*(1-u)/((sq(2-u)-tl*u)*(sq(2-u)-tl*u*sq(h)));
       return (1-M/h-(1+h)*F)/2;
    };
    return cap(at(left(z)),at(right(z)));
 }
 R moment4(R x,R z,R w){
    I f=opening_moment_lower(x.h,z.l,t.l,t.h,S);
    check(f>0);
    return point(down(S*f,2*w.h));
 }
 bool better(Cube b){
    auto [x,z,w,c,d,e,T]=b;t=T;
    Dlt=1-z;tail[0]=z;tail[1]=w;tail[2]=c;tail[3]=d;tail[4]=e;
    high=false;
    R v=x/2,X=sq(v),y=t*X;
    high=w.l>=5*S/8;
    I total=(high?moment4(x,z,w):moment3(x,z)).l;
    for(int i:{1,-1}){
       R u=bias(v,1,t,i),r=bias(v,z,t,i);
       u.h=min(u.h,z.h);
       R a=prob(v,1,t,i),b1=prob(v,z,t,i);
       R du=0-2*(1-y)/(D(i*v,z,t)*D(i*v,1,t));
       R da=i*v*((2-y)/z-t)/4;
       for(int j:{1,-1}){
          R g=bias(u,z,t,j),h=bias(r,1,t,j);
          R A=prob(u,z,t,j),B=prob(r,1,t,j);
          R Z=j*mean(u,r),H=mean(z,1),K=mean(g,h);
          R dk=((1-K*t*Z)+j*(1-K*t*(H-2*Z))*du)/mean(D(j*u,z,t),D(j*r,1,t));
          R dp=j*((t*H+(2-t*(sq(u)+u*r+sq(r)))*H/z)*du+
              t*mean(u,r)-mean(u*(2-t*sq(u)),r*(2-t*sq(r)))/z)/4;
          if(Dlt.l>0){dk=meet(dk,(h-g)/Dlt);dp=meet(dp,(B-A)/Dlt);}
          R dr=meet(dp*a+da*B,da*A+dp*b1);
          R ja=a*sq(D(j*u,z,t))/(4*z),jb=b1*sq(D(j*r,1,t))/4;
          total+=go({g,h,dk},{a*A,b1*B,dr},1,i<0?1:j>0?3:-1,ja,jb);
       }
    }
    return total>0;
 }
};
bool reduce2(Cube&b,int seq){
 auto& x=b[0];auto& z=b[1];auto& w=b[2];auto& c=b[3];auto& d=b[4];auto& e=b[5];auto& t=b[6];
 auto asc=[](R&l,R&h){l.h=min(l.h,h.h);h.l=max(l.l,h.l);};
 asc(e,d);if(seq==0){asc(d,c);asc(e,d);}
 if(seq==1){asc(e,c);asc(c,d);asc(e,c);}
 if(seq==2){asc(c,e);asc(e,d);asc(c,e);e.h=min(e.h,up(7*c.h+8*d.h,15));}
 for(R a:b)if(a.l>a.h)return true;
 R u=bias(x/2,1,t,1);
 z.l=max(z.l,u.l+S/16);if(z.l>z.h)return true;
 w.l=max(w.l,bias(u,z,t,-1).l);
 if(max({w.h,c.h,d.h})<=3*S/8)return true;
 if(6*z.h<5*S)w.l=max(w.l,5*S/6);
 if(6*w.h<5*S)z.l=max(z.l,5*S/6);
 for(R a:b)if(a.l>a.h)return true;
 return false;
}
bool fast2(Cube b){
 bounds::B r;for(int i=0;i<7;i++)r[i]=bounds::R(4*b[i].l,4*b[i].h);
 auto y=bounds::sorted7(r);
 auto t=r[6];
 auto v=bounds::old7(r);
 bounds::A a={y[3],y[4],y[5],1,y[2],y[1]};
 return bounds::lower(a,t,4)>v||bounds::lower(a,t)>v||bounds::lower({y[3],y[4],1,y[5],y[2],y[1]},t)>v||bounds::lower({y[2],y[4],y[5],1,y[3],y[1]},t)>v;
}
#ifndef ADJACENT_CHECKS
I calls=0,depth=0,old=0,exchange=0;
void cover(Cube b,int seq,int dep=0){
 if(reduce2(b,seq))return;
 if(++calls>600000000||dep>73){
    printf("[FAIL] n%lld depth %d",calls,dep);for(auto u:b)printf(" %.8f:%.8f",double(u.l)/S,double(u.h)/S);puts("");exit(1);
 }
 depth=max(depth,I(dep));
 if(fast2(b)){old++;return;}
 if(Adj{}.better(b)){exchange++;return;}
 const int W[]={5,4,5,4,2,1,2};
 int k=0;for(int j=1;j<7;j++)if(W[j]*(b[j].h-b[j].l)>W[k]*(b[k].h-b[k].l))k=j;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Cube a=b;a[k].h=b[k].l=mid;
 cover(a,seq,dep+1);cover(b,seq,dep+1);
}
#ifdef ADJACENT_STRONG
int main(int argc,char** argv){
 if(argc>2)return 1;
 for(int s=0;s<3;s++)if(argc==1||atoi(argv[1])==s){
    for(int j=0;j<4;j++){
       calls=old=depth=exchange=0;
       R h(5*S/6,S),u(0,S);
       cover({h,h,h,R(j*S/4,(j+1)*S/4),u,u,u},s);
       printf("[PASS] three high c%d tail%d nodes%lld depth%lld direct%lld swapped%lld\n",j,s,calls,depth,old,exchange);fflush(stdout);
    }
 }
 return argc==1||(atoi(argv[1])>=0&&atoi(argv[1])<3)?0:1;
}
#else
int main(){
 R u(0,S);
 for(int j=0;j<4;j++)for(int s=0;s<3;s++){
    calls=old=depth=exchange=0;
    cover({R(0,S/4),R(9*S/16,S),R(j*S/4,(j+1)*S/4),u,u,u,u},s);
    printf("[PASS] small opening w%d tail%d nodes%lld depth%lld direct%lld swapped%lld\n",j,s,calls,depth,old,exchange);fflush(stdout);
 }
}
#endif
#endif
