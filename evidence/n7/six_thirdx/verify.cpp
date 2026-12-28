#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
I sec(I x,I d,I b,bool high){
    if(b>=d)return 0;
    if(!b)return S/2;
    if(b>=x)return high?up((d-b)*up((d-b)*S,2*d),d-x):down((d-b)*down((d-b)*S,2*d),d-x);
    return high?up((S-down(b*down(b*S,d),x)),2):down((S-up(b*up(b*S,d),x)),2);
}
R debt(R x,R d,R b){return {sec(x.l,d.l,b.h,false),sec(x.h,d.h,b.l,true)};}
struct ThirdX:Eval{
 R x,d;
 Pair run(Pair v,int k,int m,R mass,R ratio){
    if(abs(m)+2+k>=8)return {0,0,0};
    R h=w[k],a=gain(v.a,h),b=gain(v.b,h);
    if(k==3){
       R X=gain(v.b,x);
       R delta=0-mass*(v.d*slp(v.a,v.b,h)+debt(x,h,v.b));
       delta=meet(delta,0-mass*(v.d*slp(v.a,v.b,x)+debt(x,h,v.a)));
       if(Dlt.l>0)delta=meet(delta,mass*(X-a)/Dlt);
       return {a,X,delta};
    }
    Pair base{a,b,0-mass*v.d*slp(v.a,v.b,h)};
    if(min(v.a.l,v.b.l)>=h.h)return run(v,k+1,m+1,mass,ratio);
    R u=cap(v.a,h),z=cap(v.b,h);
    R p=prob(u,h,t,1),q=prob(z,h,t,1);
    R slope=R(0,up(3*ratio.h,4));
    if(h.l>0)slope=cap(point(slope.h),mass*plus((2+t*(sq(h)-sq(u)-u*z-sq(z)))/(4*h)));
    if(max(v.a.h,v.b.h)>h.l||h.l==0)slope.l=0;
    R r=v.d*slope;
    if(Dlt.l>0)r=meet(r,mass*(q-p)/Dlt);
    Pair A=run(bypass(v,h,1),k+1,m+1,mass*p,ratio),B=run(bypass(v,h,-1),k+1,1-m,mass*(1-p),ratio);
    R old=blend(p,A.a,B.a),now=blend(q,A.b,B.b);
    R delta=A.d+B.d+r*(A.b-B.b);
    if(Dlt.l>0)delta=meet(delta,mass*(now-old)/Dlt);
    return {base.a+old,base.b+now,base.d+delta};
 }
 bool wins(Box B){
    x=B[0];R y=B[1];t=B[5];d=B[4];
    Dlt=plus(d-x);w[1]=B[2];w[2]=B[3];w[3]=d;
    R X=sq(left(x))/4,T=left(t*X),h=right(y);
    R k=right(cut(t*(sq(h)-X)/(1-t*X),0,S)),A=1-T,D=4-k*T;
    R slope=1-A*(1+k)/D+k*A*(k-T)/sq(D);
    I ans=((d+x)*slope/8).l;
    R U=x/2,V=d/2;
    for(int i:{1,-1}){
       R u=bias(U,y,t,i),v=bias(V,y,t,i);
       R p=prob(U,y,t,i),q=prob(V,y,t,i);
       R du=i*(1-t*mean(u,v)*(y-i*(U+V)))/(::D(i*U,y,t)+::D(i*V,y,t));
       R dp=i*(2+t*(sq(y)-sq(U)-U*V-sq(V)))/(8*y);
       for(int j:{1,-1}){
          R a=bias(u,1,t,j),b=bias(v,1,t,j);
          R f=prob(u,1,t,j);
          R da=j*du*(1-t*mean(a,b)*(1-j*(u+v)))/mean(::D(j*u,1,t),::D(j*v,1,t));
          R df=j*du*(2+t*(1-sq(u)-u*v-sq(v)))/4;
          R dm=dp*f+q*df;
          int m=i==1?1+2*j:1;
          Pair r=run({a,b,da},1,m,p*f,p*sq(::D(j*u,1,t))/4);
          ans+=r.d.l+(dm*r.b).l;
       }
    }
    return ans>0;
 }
};
namespace capped{
#include "../six_positions/bounds.cpp"
bool direct(A b){
 auto [x,y,w,e,f,t]=b;
 A a{x,y,1,w,e,f};
 I u[]={y.h,S,w.h,e.h,f.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,5);
 A c=a;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
  if(c[i].l>c[j].l)std::swap(c[i].l,c[j].l);
  if(c[i].h>c[j].h)std::swap(c[i].h,c[j].h);
 }
 A best={c[2],c[3],c[4],1,c[1],c[0]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=correction(half(x),1,0,&a[1],t,false);
 if(low>val||lower(best,t)>val)return true;
 return lower({c[2],c[3],1,c[4],c[1],c[0]},t)>val||
    lower({c[1],c[2],c[4],1,c[3],c[0]},t)>val||
    lower({c[1],c[3],c[4],1,c[2],c[0]},t)>val||
    lower({c[2],c[4],1,c[3],c[1],c[0]},t)>val||
    lower({c[3],c[4],1,c[2],c[1],c[0]},t)>val;
}
}
bool fast(Box b){
 capped::A a;
 for(int i=0;i<6;i++)a[i]=capped::R(4*b[i].l,4*b[i].h);
 return capped::direct(a);
}
using Block=std::array<R,5>;
struct Local:Eval{
 I check4(Block B,int m){
    R a=B[0],z=B[1];t=B[2]; Dlt=1-z; w[2]=B[3];w[3]=B[4];
    R X=sq(right(a)),T=t*X;
    R M=cap((1+3*X)/4,X+(1-X)*sq(1-T)/(sq(2-T)-T*t));
    R V=t*sq(a);
    R L=cap((1-V/2)/4,4*sq(1-V)*(1-V)/((sq(2-V)-V*t)*(sq(2-V)-V*t*sq(z))));
    I ans=((1-M/z-(1+z)*L)/2).l;
    for(int i:{1,-1}){
       R u=bias(a,1,t,i),v=bias(a,z,t,i);
       R p=prob(a,1,t,i),q=prob(a,z,t,i);
       R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
       R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
       for(int j:{1,-1}){
         int margin=1+j*(1+i*m);
         if(margin==4)continue;
         R r=bias(u,z,t,j),s=bias(v,1,t,j);
         R pa=prob(u,z,t,j),pb=prob(v,1,t,j);
         R E=j*mean(u,v),A=mean(r,s),C=mean(z,1);
         R dr=(1-A*t*E+j*(1-A*t*(C-2*E))*du)/mean(D(j*u,z,t),D(j*v,1,t));
         R dpa=j*((t*C+(2-t*(sq(u)+u*v+sq(v)))*C/z)*du+t*mean(u,v)-mean(u*(2-t*sq(u)),v*(2-t*sq(v)))/z)/4;
         R dm=dp*pa+q*dpa;
         if(Dlt.l>0){dr=meet(dr,(s-r)/Dlt);dm=meet(dm,(q*pb-p*pa)/Dlt);}
         Pair U=run({r,s,dr},2,margin,p*pa,p*sq(D(j*u,z,t))/(4*z));

         R c=w[2],d=w[3];
         if(c.l>0&&c.h>=min(r.l,s.l)&&c.l<=max(r.h,s.h)){

            R v=cap(hull(r,s),c),ans0=0-slp(v,v,c);
            for(int h:{1,-1})if(1+h*margin!=3){
                R k=bias(v,c,t,h),P=prob(v,c,t,h);
                R dP=h*(2+t*(sq(c)-3*sq(v)))/(4*c);
                R dk=h*(1-t*k*(c-2*h*v))/D(h*v,c,t);
                ans0=ans0+dP*gain(k,d)-P*slp(k,k,d)*dk;
            }
            R copy=margin==2?R(0):0-slp(big(r,c),big(s,c),d);
            U.d=meet(U.d,p*pa*dr*hull(ans0,copy));
         }
         ans+=U.d.l+(dm*U.b).l;
       }
    }
    return ans;
 }
};
bool exchange(Box b){
 auto [x,y,w,c,d,t]=b;
 R U=bias(x/2,y,t,1),V=bias(x/2,y,t,-1);
 if(w.l<bias(U,1,t,1).h)return false;
 I m=Local{}.check4({U,w,t,c,d},2),n=Local{}.check4({V,w,t,c,d},0);
 return mixlo(prob(x/2,y,t,1),m,n)>0;
}
#ifndef ABOVE_FIRST
int chart;
bool restrictBox(Box &b){
 auto bound=[&](int i,int j){
  b[i].h=min(b[i].h,b[j].h);
  b[j].l=max(b[i].l,b[j].l);
 };
 if(chart==4){
    bound(0,1);bound(0,4);bound(2,4);
 }else if(chart==5){
    bound(3,0);bound(0,1);bound(0,4);bound(4,2);
    bound(0,4);bound(3,0);
 }else{
    for(int i:{1,2,3,4})b[0].h=min(b[0].h,b[i].h);
    if(chart<3)bound(4,2);
    for(int i:{1,2,3,4})b[i].l=max(b[i].l,b[0].l);
 }
 for(auto a:b)if(a.l>a.h)return false;
 return true;
}
void visit(Box b,int dep=0){
 if(!restrictBox(b))return;
 if(++nodes>100000000||dep>85){printf("[FAIL] %lld d%d",nodes,dep);for(auto a:b)printf(" %.7g:%.7g",a.l/double(S),a.h/double(S));puts("");exit(1);}
 deep=max(deep,I(dep));
 bool extra=chart<3||chart==5;
 if(fast(b)||ThirdX{}.wins(b)||(extra&&exchange(b)))return;
 int W0[]={3,4,4,3,3,1},W1[]={2,8,7,4,3,2},k=0;
 int *W=extra?W1:W0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);Box a=b;a[k].h=b[k].l=m;
 visit(a,dep+1);visit(b,dep+1);
}
int main(int argc,char**argv){
 R u(0,S);
 int first=argc>1?atoi(argv[1]):0,last=argc>1?first:5;
 check(first>=0&&last<=5);
 for(chart=first;chart<=last;chart++){
  nodes=deep=0;
  visit({chart>=4?u:R(chart*S/4,(chart+1)*S/4),R(2*S/3,S),R(S/2,S),u,u,u});
  printf("[PASS] chart %d nodes %lld max %lld\n",chart,nodes,deep);fflush(stdout);
 }
}
#endif
