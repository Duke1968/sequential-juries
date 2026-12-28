#include "../six_positions/bounds.cpp"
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
R pt(I x){return {x,x};}
R mean(R x,R y){return half(x+y);}
R den(R v,R w,R t){return 2+t*v*(w-v);}
R lo(R a,R b){return {min(a.l,b.l),min(a.h,b.h)};}
R hi(R a,R b){return {max(a.l,b.l),max(a.h,b.h)};}
R hull(R a,R b){return {min(a.l,b.l),max(a.h,b.h)};}
R pos(R a){return hi(0,a);}
R mix(R p,R a,R b){
 I u=a.l>=b.l?p.l:p.h,v=a.h>=b.h?p.h:p.l;
 return {floorq(u*a.l+(S-u)*b.l,S),ceilq(v*a.h+(S-v)*b.h,S)};
}
R gain(R d,R x){
 return {4*g(d.l,x.h),4*gainup(d.h,x.l)};
}
R frac(R d,R a){
 return {d.l<=a.h?0:down(S*(d.l-a.h),d.l),d.h<=a.l?0:up(S*(d.h-a.l),d.h)};
}
R diff(R z,R c,R a,R b,R da){
 R k=pt(S+da.h),L=hull(frac(c,a),frac(z,b));
 R r=hi(pt(L.l),lo(pt(L.h),k));
 return r*(r-2*k);
}

R bound(R e,R f,R a,R b,R da){
 R A=frac(f,a),B=frac(e,b);
 R u=(A+B)*lo(0,-1-da)+A*B;
 if(f.l>e.h)u=hi(u,(gain(e,b)-gain(f,a))/(f-e));
 return hi(u,diff(e,f,a,b,da));
}
#ifndef N7_ZD_BASE_ONLY
R last(R a,R b,R da,R c,R z,R d,R t,int m){
 // Last gain, with z <= d <= c. The fifth ability is fixed at c.
 if(a.l>=c.h&&b.l>=c.h)return 0;
 R l=hull(a,b),df=0-2*da*frac(c,l);
 R r=lo(a,c),s=lo(b,c);
 R dr=a.h<=c.l&&b.h<=c.l?da:hull(da,0);
 R q=prob(b,c,t);
 R dp=(2+t*(c*c-r*r-r*s-s*s))*dr/(4*c);
 for(int i:{1,-1}){
    if(m==i*2)continue;
    R k=i>0?plusK(a,c,t):km(a,c,t),h=i>0?plusK(b,c,t):km(b,c,t);
    if(k.l>=d.h&&h.l>=z.h)continue;
    R dk=i*dr*(1-t*mean(i>0?lo(k,c):k,i>0?lo(h,c):h)*(c-i*(r+s)))/mean(den(i*r,c,t),den(i*s,c,t));
    if(i>0)dk=dk+(da-dr);
    R mass=i>0?q:1-q;
    R delta=i*dp*gain(d,k)+mass*bound(z,d,k,h,dk);
    df=df+delta;
 }
 return df;
}
R more(R u,R h,R d,R t,int m){
 R p=prob(u,h,t);
 R r=m==2?R(0):gain(d,plusK(u,h,t));
 R s=m==-2?R(0):gain(d,km(u,h,t));
 return gain(h,u)+mix(p,r,s);
}

R cond(R u,R z,R d,R c,R t,bool agree){
 R l=1-t*u*u,D=4*l-t*t*u*u*(d*d-u*u),F=4*l-t*t*u*u*(z*z-u*u);
 R ans=4*l*l*l*(d+z)/(D*F);
 for(int i:{1,-1}){
    R v=i*u,r=i>0?plusK(u,z,t):km(u,z,t),rp=i>0?plusK(u,d,t):km(u,d,t);
    R A=i>0?prob(u,z,t):1-prob(u,z,t),Ap=i>0?prob(u,d,t):1-prob(u,d,t);
    R dA=(0-v)*(2-t*(v*v+z*d))/(4*z*d);
    R dr=2*l/(den(v,z,t)*den(v,d,t));
    for(int j:{1,-1}){
      int m=1+j*(1+(agree?2*i:0));
      if(m==4)continue;
      R h=j>0?plusK(r,1,t):km(r,1,t),hp=j>0?plusK(rp,1,t):km(rp,1,t);
      if(c.h<=h.l)continue;
      R b=j>0?prob(r,1,t):1-prob(r,1,t),bp=j>0?prob(rp,1,t):1-prob(rp,1,t);
      R V=j*r,U=j*rp;
      R db=(2+t*(1-V*V-V*U-U*U))*j*dr/4;
      R dh=(1-h*t*(1-V-U))*j*dr/den(U,1,t);
      R dn=dA*b+Ap*db;
      R dt=last(h,hp,dh,c,z,d,t,m);
      R old=more(h,c,d,t,m); R delta=dn*old+Ap*bp*dt;
      if(d.l>z.h)delta=hi(delta,(Ap*bp*more(hp,c,z,t,m)-A*b*old)/(d-z));
      ans=ans+delta;
    }
 }
 return ans;
}

bool checkBox(A o,int j){
 auto [v,z,d,c,t,b]=o; (void)b;
 R q=cond(v,z,d,c,t,!j);
 return j?q.l> -S/24:q.l>S/24;
}
bool cap(A &o,int){
 for(int i=0;i<3;i++)o[i+1].l=max(o[i+1].l,o[i].l);
 for(int i=2;i>=0;i--)o[i].h=min(o[i].h,o[i+1].h);
 for(auto a:o)if(a.l>a.h)return false;
 return true;
}
int dim(A o){
 const int weights[]={3,4,4,4,1,0};
 int k=0;
 for(int i=1;i<5;i++)if(weights[i]*(o[i].h-o[i].l)>weights[k]*(o[k].h-o[k].l))k=i;
 return k;
}

I nmax=0,depth_max=0;
void recurse(A o,int j,int dep=0){
 if(!cap(o,j))return;
 if(++nmax>90000000||dep>72){
    printf("[FAIL] chart %d visits %lld depth %d",j,nmax,dep);
    for(R a:o)printf(" %.7g..%.7g",double(a.l)/S,double(a.h)/S);
    puts("");exit(1);
 }
 depth_max=max<I>(depth_max,dep);
 if(checkBox(o,j))return;
 int k=dim(o);
 I m=(o[k].l+o[k].h)/2;check(m>o[k].l);
 A l=o;l[k].h=o[k].l=m;
 recurse(l,j,dep+1);recurse(o,j,dep+1);
}
int main(){
 R b(0,S);
 for(int j=0;j<2;j++)for(int i=1;i<=3;i++){
    nmax=depth_max=0;
    recurse({R(0,3*S/4),R(max<I>(3*S/8,i*S/4),(i+1)*S/4),b,b,b,b},j);
    printf("[PASS] third-sixth %d %d visits %lld depth %lld\n",j,i,nmax,depth_max);
    fflush(stdout);
 }
}
#endif
