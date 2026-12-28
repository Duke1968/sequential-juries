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

R last(R a,R b,R da,R c,R z,R d,R t,int m){
 // Bounds on the gap quotient after four votes, d<=z<=c.
 if(a.l>=c.h)return 0;
 R e={z.l,c.h},v=hull(a,b);
 v.h=min(v.h,e.h);
 R r=lo(1,hull(a/c,b/z)),L=t*e*e;
 R df=diff(z,c,a,b,da);
 R dp=(da*(2+L*(1-3*r*r))+r*(2-L*(1+r*r)))/4;
 R pr=prob(v,e,t);
 for(int i:{1,-1}){
    if(m==i*2)continue;
    R k=i>0?plusK(v,e,t):km(v,e,t);
    if(k.l>=d.h)continue;
    R w=i>0?2+L*r*(1-r):2-t*v*(e+v);
    R dk=(2*(L*r*r-1)+i*da*(2-L*(1-2*i*r-r*r)))/(w*w);
    R p=i>0?pr:1-pr;
    df=df+i*dp*(gain(d,k)/e)-2*p*dk*frac(d,k);
 }
 if(a.h>=c.l||b.h>=z.l)df=lo(0,df);
 return df;
}
R more(R u,R h,R d,R t,int m){
 R p=prob(u,h,t);
 R r=m==2?R(0):gain(d,plusK(u,h,t));
 R s=m==-2?R(0):gain(d,km(u,h,t));
 return gain(h,u)+mix(p,r,s);
}

R cond(R u,R z,R c,R d,R t,bool agree){
 R l=1-t*u*u,D=4*l-t*t*u*u*(c*c-u*u),F=4*l-t*t*u*u*(z*z-u*u);
 R ans=4*l*l*l*(c+z)/(D*F);
 for(int i:{1,-1}){
    R v=i*u,r=i>0?plusK(u,z,t):km(u,z,t),rp=i>0?plusK(u,c,t):km(u,c,t);
    R A=i>0?prob(u,z,t):1-prob(u,z,t),Ap=i>0?prob(u,c,t):1-prob(u,c,t);
    R dA=(0-v)*(2-t*(v*v+z*c))/(4*z*c);
    R dr=2*l/(den(v,z,t)*den(v,c,t));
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
      if(c.l>z.h)delta=hi(delta,(Ap*bp*more(hp,z,d,t,m)-A*b*old)/(c-z));
      ans=ans+delta;
    }
 }
 return ans;
}

bool local(A o){
 auto [x,y,z,c,d,t]=o;
 if(z.l<S/4)return false;
 R p=prob(half(x),y,t);
 p.h=min(p.h,27*S/32);
 R g=cond(plusK(half(x),y,t),z,c,d,t,true),f=cond(km(half(x),y,t),z,c,d,t,false);
 return mix(p,g,f).l>0;
}
bool direct(A o){
 auto [x,y,z,c,d,t]=o;
 A a={x,y,z,1,c,d};
 I u[]={y.h,z.h,S,c.h,d.h};
 I top=up(x.h,4)+future(x.h/2,t.l,u,5);
 R r=lo(d,x),s=lo(hi(x,d),y),v=hi(y,d);
 R m=lo(v,z),n=hi(v,z);
 I p=lower({m,n,c,1,s,r},t,4);
 if(p>top)return true;
 top-=correction(half(x),1,0,&a[1],t,false);
 return p>top||lower({m,n,c,1,s,r},t)>top||lower({x,y,c,1,z,d},t)>top||lower({x,z,c,1,y,d},t)>top;
}
int dim(A o){
 const int weights[]={2,3,5,6,2,1};
 int k=0;
 for(int i=1;i<6;i++)if(weights[i]*(o[i].h-o[i].l)>weights[k]*(o[k].h-o[k].l))k=i;
 return k;
}struct Deriv{
 R score,v,t;
 A grad;
};
struct Tree{
 A a;
 R t;
 void push(Deriv& o,R u,R h,R M,int i,int k,R r,R slope){
    R D=den(i*u,h,t);
    R du=(1-r*t*(h-2*i*u))/D;
    R dh=(1-r*t*i*u)/D;
    R dt=(0-r*i*u*(h-i*u))/D;
    o.v=o.v+M*i*du*slope;
    o.grad[k]=o.grad[k]+M*dh*slope;
    o.t=o.t+M*dt*slope;
 }
 Deriv get(R u,int k,int m){
    Deriv o{};
    R h=a[k];
    if(k==5){
       o.score=gain(h,u);
       R w=frac(h,u);
       o.v=0-2*w;o.grad[k]=w*(2-w);
       return o;
    }
    if(k==4&&u.l>=h.h)return o;
    bool crossed=k==4&&u.h>=h.l;
    R v=u;
    if(crossed){
       h.l=max(h.l,u.l);
       v.h=min(v.h,h.h);
    }
    R plus=plusK(v,h,t),minus=km(v,h,t),p=prob(v,h,t);
    Deriv x{},y{};
    if(k+1+abs(1+m)<8)x=get(plus,k+1,1+m);
    if(k+1+abs(1-m)<8)y=get(minus,k+1,1-m);
    o.score=mix(p,x.score,y.score);
    o.t=mix(p,x.t,y.t);
    for(int i=k+1;i<6;i++)o.grad[i]=mix(p,x.grad[i],y.grad[i]);
    R delta=x.score-y.score;
    o.v=delta*(2+t*(h*h-3*v*v))/(4*h);
    o.grad[k]=delta*v*(t*(v*v+h*h)-2)/(4*h*h);
    o.t=o.t+delta*v*(h*h-v*v)/(4*h);
    push(o,v,h,p,1,k,plus,x.v);
    push(o,v,h,1-p,-1,k,minus,y.v);
    if(k==3){
        o.score=o.score+v*v;
        o.v=o.v+2*v;
    }
    if(k==4){
       o.score=o.score+gain(h,v);
       R w=frac(h,v);
       o.v=o.v-2*w;o.grad[k]=o.grad[k]+w*(2-w);
       if(crossed){
         o.score=hull(o.score,0);o.v=hull(o.v,0);o.t=hull(o.t,0);
         o.grad[4]=hull(o.grad[4],0);o.grad[5]=hull(o.grad[5],0);
       }
    }
    return o;
 }
 Deriv go(){
    Deriv f=get(half(a[0]),1,1);
    f.grad[0]=half(f.v);f.grad[3]=f.t;
    return f;
 }
};
int rankseq[3][6]={{1,2,4,3,0,5},{1,2,4,3,5,0},{5,2,4,3,1,0}};
int altseq[3][6]={{0,2,4,3,1,5},{5,2,4,3,1,0},{1,2,4,3,5,0}};
int locseq[3][6]={{0,1,4,3,2,5},{5,1,4,3,2,0},{1,5,4,3,2,0}};
int coords[3][5]={{4,0,1,2,3},{0,4,1,2,3},{0,1,4,2,3}};
bool cutr(A &a,int i){
 int *q=coords[i];
 for(int j=1;j<5;j++)a[q[j]].l=max(a[q[j]].l,a[q[j-1]].l);
 for(int j=3;j>=0;j--)a[q[j]].h=min(a[q[j]].h,a[q[j+1]].h);
 for(R h:a)if(h.l>h.h)return false;
 return true;
}
bool taylor(A o,int i){
 auto [x,y,z,c,d,t]=o;
 if(y.l<S/10||z.l<S/4)return false;
 A a{x,y,z,1,c,d},b,c0,c1;
 R mt=pt((t.l+t.h)/2);
 int *q=rankseq[i];
 for(int j=0;j<6;j++)c0[j]=pt((a[j].l+a[j].h)/2);
 for(int j=0;j<6;j++)b[j]=a[q[j]],c1[j]=c0[q[j]];
 I tail[]={c0[1].h,c0[2].h,S,c0[4].h,c0[5].h};
 I up0=up(c0[0].h,4)+future(c0[0].h/2,mt.l,tail,5)-correction(half(c0[0]),1,0,&c0[1],mt,false);
 I v=4*(lower(c1,mt)-up0);
 for(int *s:{altseq[i],locseq[i]}){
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

I seen=0,depth_Max=0,leaf[3];
void rec(A o,int j,int dep=0){
 if(!cutr(o,j))return;
 if(++seen>250000000||dep>85){
    printf("[FAIL] rank %d %lld %d",j,seen,dep);for(auto v:o)printf(" %.7g..%.7g",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 depth_Max=max<I>(depth_Max,dep);
 if(direct(o)){leaf[0]++;return;}
 if(local(o)){leaf[1]++;return;}
 if(taylor(o,j)){leaf[2]++;return;}
 int k=dim(o);I m=(o[k].l+o[k].h)/2;check(m>o[k].l);
 A l=o;l[k].h=o[k].l=m;
 rec(l,j,dep+1);rec(o,j,dep+1);
}
#ifndef ZC_HELPERS
int main(int argc,char**argv){
 R b(0,S);
 int first=argc==2?atoi(argv[1]):0;
 int last=argc==2?first:2;
 for(int r=first;r<=last;r++){
 check(r>=0&&r<=2);
 for(int i=0;i<4;i++){
    seen=depth_Max=leaf[0]=leaf[1]=leaf[2]=0;
    rec({b,b,R(i*S/4,(i+1)*S/4),R(8*S/13,S),b,b},r);
    printf("[PASS] rank %d chart %d %lld visits depth %lld direct %lld local %lld centered %lld\n",r,i,seen,depth_Max,leaf[0],leaf[1],leaf[2]);fflush(stdout);
 }
 }
}
#endif
